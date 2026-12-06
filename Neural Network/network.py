
import numpy as np


def relu(z):
    return max(0, z)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def linear(z):
    return z


class neuron:
    def __init__(self, weight, activation, bias):
        self.weight = np.array(weight)
        self.activation = activation
        self.bias = bias

    def output(self, x):
        z = np.dot(self.weight, x) + self.bias
        return self.activation(z)


class network:
    def __init__(self, layers):
        self.layers = layers
        self.inputs = None
        self.output = None

    def network_output(self, inputs):
        outputs = inputs

        for layer in self.layers:
            replace = []
            for n in self.layers[layer]:
                replace.append(n.output(outputs))
            outputs = replace

        print(outputs)
        return outputs


if __name__ == "__main__":
    value = float(200)

    one = neuron(weight=[1], activation=relu, bias=1)
    two = neuron(weight=[1], activation=relu, bias=0)
    three = neuron(weight=[1], activation=relu, bias=-1)

    four = neuron(
        weight=[1, -2, 1],
        activation=linear,
        bias=0
    )

    neural_network = network({
        1: [one, two, three],
        2: [four]
    })

    neural_network.network_output([value])
