"""NeuronAI Prototype 000: three threshold neurons, event-driven.

Run: python NeuronAI_Three_Neurons.py

Simplifications: fixed excitatory connections, no leakage, no learning, no
refractory period, no time delay. All numbers are unitless toy-model values.
"""
from collections import deque


class Neuron:
    def __init__(self, name, threshold):
        self.name = name
        self.threshold = threshold
        self.potential = 0
        self.spikes = 0
        self.outgoing = []

    def connect(self, target, weight=1):
        """Create a pre-existing connection; firing does not create links."""
        self.outgoing.append((target, weight))

    def receive(self, strength):
        """Accumulate input; return True on a spike, then reset."""
        self.potential += strength
        if self.potential >= self.threshold:
            self.potential = 0
            self.spikes += 1
            return True
        return False


def deliver_stimulus(start, strength=1):
    """Deliver one external input and propagate all generated events."""
    queue = deque([(start, strength)])
    fired = []
    while queue:
        neuron, signal = queue.popleft()
        if neuron.receive(signal):
            fired.append(neuron.name)
            for target, weight in neuron.outgoing:
                queue.append((target, weight))
    return fired


def main():
    a = Neuron("A", threshold=3)
    b = Neuron("B", threshold=2)
    c = Neuron("C", threshold=2)
    a.connect(b, weight=1)
    b.connect(c, weight=1)

    for pulse in range(1, 13):
        fired = deliver_stimulus(a, strength=1)
        print(f"Pulse {pulse:>2}: fired={fired or '-'} | "
              f"A={a.potential} B={b.potential} C={c.potential}")

    assert (a.spikes, b.spikes, c.spikes) == (4, 2, 1)
    print(f"Spike totals: A={a.spikes}, B={b.spikes}, C={c.spikes}")


if __name__ == "__main__":
    main()