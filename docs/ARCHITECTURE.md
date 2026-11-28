# Prototype Architecture · Version 000

## Current minimal rules
Each neuron has a threshold, stored potential and outgoing weighted connections. `receive(strength)` adds the incoming signal; if potential reaches threshold, it emits a Boolean spike event and resets potential to zero. A separate propagation function takes pending `(neuron, strength)` events from a `collections.deque`; when a neuron fires, its outgoing connections enqueue new events.

`connect(target, weight)` runs at setup to register a **directed** connection in `outgoing`. Creating a connection is not the same as transmitting a spike; neither is synaptic learning. `spikes` / `spike_count` counters and neuron names are diagnostic conveniences, not a necessary neural mechanism.

## Three-neuron scenario
`A (threshold 3) --(+1)--> B (threshold 2) --(+1)--> C (threshold 2)`.
External pulses of +1 target A. At pulse 3, A fires; pulse 6, A and B fire; pulse 12, A, B and C fire. No input decay, event timestamps, or plasticity are modelled.

## Local versus global state
- Per-neuron state: threshold, potential, outgoing connection records (and optional diagnostic counters).
- Per-`deliver_stimulus` execution: ephemeral queue and list of neurons that fired during this call.
- Phase 002 design proposal: a persistent network-owned timed scheduler, with neuron-local state retained. Same-timestamp signals should be merged according to a documented rule before the target's threshold check.

## Known design risks
- Sequential event evaluation can create order-dependent outcomes for simultaneous mixed-sign inputs or recurrent networks.
- Zero-delay recurrent pathways may create unbounded propagation.
- Current `deque` ordering is *not* a physical time model; its CPU latency does not automatically translate to a neuronal delay.
- The initial prototypes are single-threaded and not parallel neural simulations.

## Engineering policy
Preserve the simple baseline; add test cases for new mechanisms and compare measured correctness, efficiency and stability before increasing complexity.
