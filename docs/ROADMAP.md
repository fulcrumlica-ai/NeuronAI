# NeuronAI Roadmap

Updated: 2026-11-28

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

## Research loop
Define hypothesis → implement minimal rule → test and save results → explain and revise → rerun controlled tests. Scale only after validating behavior.

**Status boundary:** Experiment 001 and Phase 002 have not been run or benchmarked. No claim about 2,000-unit accuracy or speed is currently supported.
