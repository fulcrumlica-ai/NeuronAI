# NeuronAI — Code-first Research on Minimal Neuron Mechanisms

**Research status: prototype stage · updated 2026-11-28**

NeuronAI explores the smallest biologically motivated and computationally affordable mechanisms needed for learning, memory, adaptation, and eventually more flexible intelligent behavior. It is **not** a complete brain simulation, and early task success must not be interpreted as general intelligence.

**Research loop:** design rules → implement code → run controlled experiments → analyze (mathematically when useful) → revise one mechanism → repeat.

## What works today: Prototype 000

A fixed chain of three threshold neurons: `A → B → C`. Input pulses (+1) accumulate at A; each spike sends weighted input to the next connected neuron. Thresholds are A=3, B=2, C=2; weights are +1. After 12 input pulses, A fires 4 times, B fires 2 times and C fires once. The model uses a temporary event queue, and does **not** currently implement leak, synaptic learning, inhibition, refractory periods, biological voltages, or simulated time.

Run either implementation with Python 3.9+ (standard library only):

```bash
python prototypes/NeuronAI_Three_Neurons.py
python prototypes/NeuronAI_Prototype_000.py --test
python -m unittest discover -s tests -v
```

Open `prototypes/NeuronAI_Prototype_000_Interactive.html` in a browser for the HTML demonstration. The two Python files deliberately preserve both the beginner tutorial implementation and the experimental network implementation; do not interpret them as two alternative scientific theories.

## Goals and status

| Workstream | Status | Objective |
|---|---|---|
| Prototype 000 | Implemented and tested | Three connected threshold neurons and event propagation |
| Experiment 001 | Proposed; not implemented | Approximately 2,000 units distinguishing handwritten 0 versus 1 through local plasticity, aiming for >=90% held-out accuracy with controls |
| Phase 002: scheduling | Planned; not implemented | Explicit simulated time, network-level scheduling, and order-independent integration of simultaneously arriving inputs |

**The workstreams are not numbered as a strict timeline.** Phase 002 may be implemented before or during Experiment 001 if temporal correctness becomes necessary.

## Repository navigation

- `prototypes/` — both Python baselines and the interactive HTML illustration.
- `docs/NEURONAI_RESEARCH_RULES.txt` — code-first method and decision principles.
- `docs/NEURONAI_PROJECT_GOALS.md` — project charter, initial classification experiment, evaluation criteria.
- `docs/NEURONAI_PHASE_002_EVENT_SCHEDULING.txt` — planned scheduling research.
- `docs/ROADMAP.md` — near-term milestones and acceptance gates.
- `docs/OPEN_QUESTIONS.md` — unresolved scientific and engineering questions.
- `docs/ARCHITECTURE.md` — meaning and limitations of the current neuron/queue design.
- `tests/` — executable regression checks.

## Research discipline

Keep baseline and experimental implementations separate; record parameters, random seeds, data splits, metrics, cost, and versions. Do not claim learning until plastic connections show improved held-out behavior against a fair frozen-weight control. Same-timestamp events must be specified by explicit simulation-time semantics, not by CPU scheduling order.

## Scope and licensing

No third-party datasets or external code are bundled. A license has not yet been chosen; please select one before sharing this repository as open source. **Private visibility is recommended until that decision.**