"""NeuronAI Prototype 000 — three connected threshold neurons.

Research model (not a full biological neuron):
    input -> add to stored potential -> compare with threshold
    -> on firing, reset potential and send a weighted event to targets.

Run: python NeuronAI_Prototype_000.py
     python NeuronAI_Prototype_000.py --pulses 12
     python NeuronAI_Prototype_000.py --test

No dependencies beyond Python 3.9+.
"""

from collections import deque
from dataclasses import dataclass, field
import argparse


@dataclass
class Neuron:
    name: str
    threshold: float
    potential: float = 0.0
    spike_count: int = 0
    outgoing: list[tuple[str, float]] = field(default_factory=list)

    def receive(self, strength: float) -> bool:
        """Accumulate one input. Return True only if this neuron fires."""
        self.potential += strength
        if self.potential >= self.threshold:
            self.potential = 0.0  # intentionally simple reset, no leak
            self.spike_count += 1
            return True
        return False


class ThreeNeuronNetwork:
    def __init__(self) -> None:
        self.neurons = {
            "A": Neuron("A", threshold=3),
            "B": Neuron("B", threshold=2),
            "C": Neuron("C", threshold=2),
        }
        # Connect before stimulating: A -> B -> C.
        self.connect("A", "B", weight=1)
        self.connect("B", "C", weight=1)

    def connect(self, source: str, target: str, weight: float) -> None:
        """Register a directed synapse: source spike sends weight to target."""
        if source not in self.neurons or target not in self.neurons:
            raise ValueError("Both ends of a synapse must exist")
        self.neurons[source].outgoing.append((target, weight))

    def stimulate(self, target: str = "A", strength: float = 1) -> list[str]:
        """Deliver an external pulse, then process all resulting spike events.

        No global time-step scan is necessary: inactive neurons are untouched.
        """
        if target not in self.neurons:
            raise ValueError(f"Unknown neuron: {target}")
        events = deque([(target, strength)])
        fired: list[str] = []

        while events:
            neuron_name, input_strength = events.popleft()
            neuron = self.neurons[neuron_name]
            if neuron.receive(input_strength):
                fired.append(neuron_name)
                for next_neuron, synaptic_weight in neuron.outgoing:
                    events.append((next_neuron, synaptic_weight))
        return fired

    def potentials(self) -> dict[str, float]:
        return {name: neuron.potential for name, neuron in self.neurons.items()}

    def spike_counts(self) -> dict[str, int]:
        return {name: neuron.spike_count for name, neuron in self.neurons.items()}


def run_experiment(pulses: int = 12) -> ThreeNeuronNetwork:
    if pulses < 0:
        raise ValueError("pulses must be nonnegative")
    network = ThreeNeuronNetwork()
    print("NeuronAI Prototype 000 | A (threshold 3) -> B (2) -> C (2)")
    print("Each external pulse adds +1 to A. Synaptic weights are +1.\n")
    print("Pulse | Fired this pulse | A potential | B potential | C potential")
    print("------|------------------|-------------|-------------|------------")
    for pulse in range(1, pulses + 1):
        fired = network.stimulate("A", strength=1)
        p = network.potentials()
        print(f"{pulse:>5} | {(', '.join(fired) or '-'):16} |"
              f" {p['A']:>11g} | {p['B']:>11g} | {p['C']:>11g}")
    print("\nTotal spikes:", network.spike_counts())
    return network


def test_network() -> None:
    network = ThreeNeuronNetwork()
    assert network.spike_counts() == {"A": 0, "B": 0, "C": 0}
    for pulse in range(1, 13):
        fired = network.stimulate()
        if pulse == 3:
            assert fired == ["A"]
            assert network.potentials() == {"A": 0, "B": 1, "C": 0}
        if pulse == 6:
            assert fired == ["A", "B"]
            assert network.potentials() == {"A": 0, "B": 0, "C": 1}
        if pulse == 12:
            assert fired == ["A", "B", "C"]
    assert network.spike_counts() == {"A": 4, "B": 2, "C": 1}
    assert network.potentials() == {"A": 0, "B": 0, "C": 0}
    print("PASS: 3, 6, and 12 stimulus pulses produce the expected spikes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pulses", type=int, default=12)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        test_network()
    else:
        run_experiment(args.pulses)
