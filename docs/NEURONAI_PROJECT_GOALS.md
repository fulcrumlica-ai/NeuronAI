# NeuronAI — Research Mission & First Milestone

**Project Charter | Version 1.0 | 28 November 2026**  
**中文：NeuronAI 项目愿景、短期目标与首个实验定义**

## 1. Project mission | 长期目标

**Mission.** Identify the smallest, computationally efficient set of neuron-level mechanisms capable of supporting **learning, memory, and adaptation**, with the long-term ambition of studying how more general intelligent behavior might emerge.

NeuronAI is **biologically inspired, not a full biological reconstruction**. We will favor simple mechanisms that preserve important neural functions while remaining computationally feasible. Biological realism is a research criterion, not permission to add complexity without evidence. Increasing neuron count is not, by itself, evidence of intelligence.

**Central research question:** *What minimum neuronal mechanisms are needed for learning and increasingly flexible behavior to emerge?*

**中文概要：** 在可承受的算力内，用尽可能少、又具有生物意义的机制探索学习、记忆与适应。我们不把“神经元数量变多”直接等同于智能。

## 2. Research method | 核心研究方式

NeuronAI follows one reproducible, **code-first experimental loop**:

1. **Design rules** — define neuron state, input, connections, firing, and a testable learning hypothesis.
2. **Implement in code** — create one transparent and efficient simulation.
3. **Run controlled experiments** — compare learning and non-learning conditions, measure performance and computational cost.
4. **Analyze results** — use observed behavior first and mathematics when it helps explain or improve the model.
5. **Revise one mechanism at a time** — then rerun the same tests.

**Operating principle:** mathematics is an analysis tool, not a separate mathematical simulator that must run alongside the code. Keep code, datasets, seeds, configuration, and results reproducible. For later sparse spike-based experiments, consider event-driven execution.

## 3. Short-term objective | 短期目标

**Experiment 001: Learn to distinguish handwritten 0 from handwritten 1.**

The initial task is **binary visual classification**, using 28 × 28 grayscale images of handwritten digits 0 and 1, such as the corresponding subset of MNIST. Pictures are chosen before words because pixels provide a direct numerical input; language introduces additional symbol-encoding questions.

**Target network size: approximately 2,000 simple units** as a provisional budget:

| Layer / role | Approximate units | Purpose |
|---|---:|---|
| Input encoders | 784 | One signal per image pixel |
| Processing neurons | 1,200 | Local connections and potential learning |
| Output/readout | 2 | Evidence for class 0 versus class 1 |
| **Total** | **1,986** | **About 2,000 units** |

*Counting note:* input encoders are processing elements, not necessarily fully simulated biological neurons; the architecture is a starting proposal, not a claim that precisely 1,986 neurons are required. Connectivity can be sparse and must be specified in the experiment configuration.

### Minimal neuron rule | 最简神经元机制

Start with **weighted input plus threshold**: each unit sums incoming active signals and fires if the total reaches its threshold. In notation, for an optional discrete update step:

`fire_i = 1 if sum_j(weight_ij × input_j) + bias_i >= threshold_i else 0`

This rule requires no derivative calculation in the runtime simulation. It is **not a learning rule**: learning additionally requires some mechanism that changes connections through experience. We will initially investigate **local synaptic plasticity**, such as a simple Hebbian-style update, with normalization or competition only when testing shows they are needed. No backpropagation is required for the initial biological-learning hypothesis.

A useful distinction: a fixed threshold network may **classify**, but it does not necessarily **learn**. We must demonstrate that training changes the network's behavior.

## 4. Success criteria | 如何判定成功

**Proposed milestone:** achieve **at least 90% accuracy on held-out 0-vs-1 test images**. This is a chosen research target, **not a performance prediction**.

To count as a meaningful result, the model must also:

- **Learn from experience:** a network with plastic connections should improve over an otherwise comparable network with frozen connections, evaluated under a fair and clearly documented protocol.
- **Generalize:** final results must come from images that were not used to update weights, select hyperparameters, or assign class labels. If an unsupervised network needs a class-to-output mapping, determine that mapping using training/validation data only.
- **Remain reliable:** report results over multiple fixed random seeds and include per-class performance, not just a single accuracy number.
- **Stay computationally practical:** record runtime, memory usage, unit activity, and connection count on the tested hardware.
- **Support causal analysis:** use ablations to test whether each additional mechanism genuinely helps.

**Control comparisons:** (A) untrained/frozen network; (B) network with local plasticity; and (C) a simple conventional classifier as a task-difficulty benchmark. A conventional classifier is a reference point, not evidence of biological realism.

**Important limitation:** success in digit recognition would demonstrate task-specific pattern learning, **not human-like understanding or AGI**.

## 5. Experimental plan | 第一轮路线

| Phase | Action | Question to answer |
|---|---|---|
| 001-A — Baseline | Encode digits, run fixed-weight threshold network, and measure cost | What can the untrained system do? |
| 001-B — Plasticity | Add one local learning rule; record weight and activity changes | Do interactions alter behavior? |
| 001-C — Generalization | Evaluate on untouched test images across repeated seeds | Does learning transfer beyond training samples? |
| 001-D — Ablation | Remove or vary one mechanism at a time | Which mechanism is necessary? |
| 001-E — Analysis | Examine errors, efficiency, stability, and mathematics as needed | Why did the model succeed or fail? |

**Decision gate:** only after credible, reproducible learning should we expand toward all 10 digits, noise robustness, temporal integration, inhibition, recurrent memory, or a larger network. Add complexity for a testable reason, not because it looks more brain-like.

## 6. Deliverables & open questions | 交付物与待研究问题

**Experiment 001 deliverables:** executable simulator; documented neuron and plasticity rules; dataset preprocessing and train/validation/test separation; saved configurations and random seeds; accuracy and resource-use report; frozen-weight controls; and a short analysis of what was learned and what remains unknown.

**Open questions for the first implementation:** Which local learning update is both stable and biologically motivated? How should output classes be assigned without introducing hidden global training? How sparse should connections be? Does simple threshold firing require additional competition or homeostatic control to avoid all units firing together?

**Project commitment:** **design simple rules → write code → experiment → analyze mathematically when useful → revise → experiment again.**

*Reference: NEURONAI_RESEARCH_RULES.txt (project research workflow, version 1.0).* 