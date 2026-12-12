import numpy as np
import itertools

def relu(z):
    return max(0, z)

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def linear(z):
    return z

def tanh(z):
    return np.tanh(z)

class neuron:
    def __init__(self,weights: list,bias,activation):
        self.weights = weights
        self.bias = bias
        self.activation = activation

    def weight(self,original,new):
        index = self.weights.index(original)
        self.weights[index] = new

    def bais(self,new):
        self.bias = new

    def calculate(self,inputs):
        outputs = []
        for index,_ in enumerate(inputs):
            outputs.append(_*self.weights[index])

        return self.activation(np.sum(outputs)+self.bias)

class NeuralNetwork:
    def __init__(self):
        self.layers = {}
        self.count = itertools.count(1)

    def calculate(self,inputs):
        for layer in self.layers:
            temp = [n.calculate(inputs) for n in self.layers[layer]]
            inputs = temp

        return inputs

    def add_layer(self,neurons):
        self.layers[next(self.count)] = neurons

    def train(self):
        pass

if __name__ == "__main__":
    network = NeuralNetwork()
    hidden_layer = [
        neuron([-1.4],1,linear),
        neuron([-2], 1, linear),]
    output_layer = [
        neuron([1,1],0,linear)
    ]
    network.add_layer(hidden_layer)
    network.add_layer(output_layer)

    print(network.calculate([5]))
