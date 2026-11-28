"""Regression checks for both educational and structured three-neuron prototypes."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "prototypes"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    # dataclasses need their defining module to be in sys.modules
    import sys
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class NeuronPrototypeTests(unittest.TestCase):
    def test_beginner_prototype(self):
        mod = load("NeuronAI_Three_Neurons.py", "beginner_neurons")
        a, b, c = [mod.Neuron(n, t) for n, t in (("A", 3), ("B", 2), ("C", 2))]
        a.connect(b)
        b.connect(c)
        pulse_events = [mod.deliver_stimulus(a) for _ in range(12)]
        self.assertEqual(pulse_events[2], ["A"])
        self.assertEqual(pulse_events[5], ["A", "B"])
        self.assertEqual(pulse_events[11], ["A", "B", "C"])
        self.assertEqual((a.spikes, b.spikes, c.spikes), (4, 2, 1))
        self.assertEqual((a.potential, b.potential, c.potential), (0, 0, 0))

    def test_structured_network(self):
        mod = load("NeuronAI_Prototype_000.py", "structured_neurons")
        net = mod.ThreeNeuronNetwork()
        pulse_events = [net.stimulate() for _ in range(12)]
        self.assertEqual(pulse_events[2], ["A"])
        self.assertEqual(pulse_events[5], ["A", "B"])
        self.assertEqual(pulse_events[11], ["A", "B", "C"])
        self.assertEqual(net.spike_counts(), {"A": 4, "B": 2, "C": 1})


if __name__ == "__main__":
    unittest.main()
