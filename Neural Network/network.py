import numpy as np

def relu(z):
    return max(0, z)

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def linear(z):
    return z

def tanh(z):
    return np.sinh(z)/np.cosh(z)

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

class network:
    def __init__(self,input_layer,hidden_layers,output_layer):
        self.input_layer = input_layer
        self.hidden_layers = hidden_layers
        self.output_layer = output_layer

    def calculate(self):
        inputs = self.input_layer

        for layer in self.hidden_layers:
            temp = []
            for n in self.hidden_layers[layer]:
                temp.append(n.calculate(inputs))
            inputs = temp

        return [out.calculate(inputs) for out in self.hidden_layers]

if __name__ == "__main__":
    l = [2,5]
    n1 = neuron([-1.5,1.5],1,linear)
    n1.calculate([2,5])
