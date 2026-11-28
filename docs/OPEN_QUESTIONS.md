# Open Questions / 待研究问题

Updated: 2026-11-28 · Questions below are **unresolved**, not experimental findings.

## Q-001 — What neuron mechanisms are truly necessary?
What can a weighted-sum-and-threshold neuron achieve, and which additions (leak, refractory period, inhibition, recurrent state, local plasticity, adaptation) add experimentally measurable learning or stability? Start with simple units; justify complexity through ablation tests.

## Q-002 — Does queue order distort simultaneous neuronal activity?
The current `deque` handles events one at a time. Biological neurons often act at overlapping times; does sequential processing create **model-time** artifacts if multiple excitatory/inhibitory inputs are intended to arrive simultaneously? Distinguish CPU time (wall-clock execution) from simulated neural time.

**Hypothesis to test:** same-timestamp input aggregation followed by one threshold evaluation per target provides order-independent semantics. Test different queue permutations and compare final potentials, spike events and timestamps. Check feedback-loop behavior explicitly.

## Q-003 — What scheduler yields correct time semantics at reasonable cost?
Compare a global timestamped priority/event queue with event batching and vectorized fixed-step updates. Measure runtime, peak memory, event throughput, and queue growth at 3 / 100 / 1,000 / ~2,000 neurons under identical activity and connectivity patterns. Do not assume real parallel computation is mandatory.

## Q-004 — What actually counts as learning?
Fixed weighted connections plus threshold firing produce signal propagation, **not** autonomous learning. Which local synaptic plasticity rule improves held-out classification beyond a comparable fixed-weight network? How to prevent unsupervised readout label assignment from leaking test labels?

## Q-005 — How should we measure biological fidelity and practical efficiency?
Which abstractions preserve useful behavior without simulating ion channels or morphology? How should we quantify events/sec, memory per neuron/synapse, stability, activity sparsity, and temporal sensitivity?

## Q-006 — What does 'about 2,000 neurons' mean?
The proposed count includes 784 input encoders + 1,200 processing neurons + 2 readout units. Input encoders may not be fully simulated biological neurons. Report unit and synapse counts separately; do not equate unit count with biological fidelity.

## Caveat about current code
The teaching prototype resets potential to zero immediately on firing, processes each queued event sequentially, and has no time delay or learning. Its results are useful as a software baseline, not evidence of biological simultaneity.
