# NeuronAI Roadmap

Updated: 2026-12-17

## Prototype 000 — three-neuron baseline (implemented)
- [x] Simple neuron state and threshold firing
- [x] Directed, fixed weighted connections
- [x] Per-call event queue and sequential propagation
- [x] Reproduce firing at pulses 3, 6, and 12
- [x] Interactive HTML visualization
- [ ] Test inhibitory and mixed inputs, time dependence, and stability (separate experiments)

## Experiment 001 — two-digit recognition (planned)
- [ ] Define image-to-signal encoding for 28×28 handwritten 0 and 1
- [ ] Implement a baseline near 784 encoders + 1,200 processing units + 2 readouts (provisional architecture)
- [ ] Specify and implement one local plasticity rule
- [ ] Compare fair trainable and frozen-weight controls; add a conventional classifier benchmark
- [ ] Evaluate on held-out images: target ≥90% accuracy (not guaranteed), multiple seeds, per-class results
- [ ] Report time, memory, activity, connectivity, failure modes, and ablations

## Phase 002 — temporal dynamics, membrane leak, and scheduling (planned)
- [ ] Keep Prototype 000 as a no-leak baseline for controlled comparison
- [ ] Introduce explicit simulation timestamps and a network-level scheduler
- [ ] Add tau and last_update to each neuron; apply exponential decay toward resting potential on the next event (lazy update)
- [ ] Combine simultaneous input signals per target before a single decay, integration, and threshold check
- [ ] Compare rapid versus spaced pulses to test temporal summation and potential recovery
- [ ] Run leakage ablations against the original no-decay model
- [ ] Define deterministic handling for simultaneous arrivals and feedback loops
- [ ] Verify that input arrival order does not change outcomes for equal timestamps
- [ ] Benchmark at 3 / 100 / 1,000 / ~2,000 neurons; track runtime, memory, throughput, and event queue growth
- [ ] Compare event-driven and batched/vectorized approaches under equivalent rules

## Phase 003 — excitation, inhibition and firing-threshold model construction (planned)
- [ ] Determine minimal neuron-local rules for excitatory and inhibitory integration and firing thresholds.
- [ ] Prioritize independent excitatory and inhibitory sliding time windows (candidate, not established biological law); compare against a shared window and Phase 002 LIF baseline.
- [ ] Compare subtractive inhibition and temporary effective-weight modulation; vary window lengths, weights, threshold and arrival timing.
- [ ] Define simultaneous arrivals, expiration-triggered checks, reset and refractory policies; test order independence.
- [ ] Investigate selective and dynamic inhibition only if simpler rules prove insufficient.
- [ ] Compare spike timing, response to mixed inputs, runtime and memory on CPU; evaluate GPU batching later.
- [ ] Select the simplest adequate model based on controlled experiments, not assumed optimality.

- [ ] Model 1: integer activation state, with additive excitation/subtractive inhibition or temporary fixed-point modulation of future excitatory weights. Include recovery toward rest: store last update time and apply a bounded integer leak based on elapsed simulation time (candidate: one unit per interval, clamped toward zero; preserve fractional elapsed intervals). Avoid polling inactive neurons; compare against periodic updates. Define reset, inhibition expiry and rounding policies. Benchmark rather than assume integer arithmetic is faster.
- [ ] Model 2 — single sliding time window: use one shared interval (t-W,t] for excitatory and inhibitory arrivals. Delete expired events; maintain counts or weighted sums, with no explicit membrane voltage or leak. Fire when the effective score reaches a configurable threshold. Compare subtractive inhibition with temporary firing suppression (gating). Batch simultaneous arrivals and use event-driven updates; schedule expiry checks if expiry can enable firing.
  - Refractory period: after firing, prohibit further spikes until a configurable timestamp. Research whether inputs arriving during this period are discarded or retained; whether the window continues in simulation time, pauses, or restarts; whether pre-spike events remain eligible after recovery; and whether recovery itself triggers a threshold check. Compare clear-on-fire versus retention policies; no policy is finalized.
  - Illustrative parameters: W=10 ms, threshold=3, refractory duration=2 ms; not biological constants. Compare spike timing, repeated firing, mixed inputs, memory and CPU runtime.
- [ ] Model 3 — dual sliding time windows: separate excitatory and inhibitory validity durations and histories; combine their effective contributions for firing decisions. Detailed rules to be developed next. Compare with Model 2 under identical input schedules.

- [ ] Time-bucket optimization (Models 2 and 3, not a separate neuron mechanism): aggregate incoming excitatory/inhibitory counts or weighted sums into fixed-duration bins, e.g. 2 ms bins for a 10 ms window. Use a circular buffer with bucket timestamps and running totals; subtract expired bucket totals and clear/reuse slots rather than delete individual events. Advance lazily on events, including long silent gaps; preserve same-time batching and refractory semantics. Five aligned bins cover 10 ms at bucket boundaries; arbitrary query times may require a partial boundary bin or an approximation. Compare against exact timestamp queues for spike timing, memory, CPU throughput and later GPU batching. Bucket width is provisional; no performance advantage is assumed before testing.

### High-priority cross-model mechanism — Coincidence detection
- [ ] HIGH IMPORTANCE: evaluate coincidence detection across Models 1–3 as a candidate foundational capability for temporal information processing, not a proven universal requirement.
- [ ] Track distinct presynaptic source IDs and arrival times within a configurable short coincidence window. Compare repeated spikes from one source with near-simultaneous spikes from multiple sources at matched total input strength.
- [ ] Test a source-diversity threshold (e.g., two distinct sources within 2 ms), optionally combined with the existing firing threshold, inhibition and refractory rules. Parameters are illustrative, not finalized.
- [ ] Use the shared event scheduler and same-time batching; compare exact timestamps with bucket approximations that preserve source identity where required.
- [ ] Run ablations with and without explicit coincidence detection; measure temporal discrimination, spike timing, memory and CPU throughput, and later GPU suitability. Determine whether existing integration already provides adequate coincidence sensitivity.

## Decision update — 2026-12-17: two parallel propagation paths (planned)

Retain outgoing synapses in each neuron's connection list (target ID, signed weight, optional propagation delay). Compare two execution paths independently of the neuron model:

- Path A — Global Event Schedule: on firing, traverse outgoing connections and enqueue deliveries at simulation time plus delay. Advance to the next event; batch equal-time inputs per target before threshold evaluation. Schedule expiry and refractory release when they can trigger firing. No wall-clock sleeping.
- Path B — Direct Broadcasting: on firing, traverse the same outgoing connections and deliver directly to target neurons without a global future-event queue. Start with immediate delivery as a baseline; document traversal-order dependence and guard against unbounded recursive feedback. Also test synchronous round-based broadcasting (buffer outgoing inputs, apply together next round) as an order-controlled variant. Rounds may represent fixed time steps; arbitrary delays require additional buffering or scheduling.

Compare both paths using identical topology, weights, input streams, reset rules and seeds wherever semantics permit. Test chains, converging excitation/inhibition, feedback loops and coincidence detection. Measure spike traces, order sensitivity, runtime, peak memory and throughput. Compare equivalent fixed-delay semantics separately from experiments that intentionally differ in timing. Neither path is presumed faster or selected as final.

Current active neuron candidates: M1 floating-point state (Float32 baseline, explicit recovery rule) and M2 single sliding window. The earlier integer representation and M3 dual-window design remain historical/deferred candidates, not current core models. Coincidence detection remains high importance for both active models. No implementation or benchmark is claimed by this decision.

## Research loop
Define hypothesis → implement minimal rule → test and save results → explain and revise → rerun controlled tests. Scale only after validating behavior.

**Status boundary:** Experiment 001 and Phases 002–003 have not been run or benchmarked. No claim about 2,000-unit accuracy or speed is currently supported.
