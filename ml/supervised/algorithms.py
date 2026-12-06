import numpy as np
import pandas as pd
from ml import numerics as calculation

class Algorithm:
    def __init__(self,data):
        self.df = data
        self.w = []

    def scale_feature(self, target):
        features = self.df.drop(columns=[target])

        means = features.mean()
        stds = features.std().replace(0, 1)

        scaled = (features - means) / stds
        scaled.insert(0, "bias", 1.0)

        return scaled, means, stds

    def Nearest_Neighbour_Classification(self,values, node=None):
        if not isinstance(values,list):
            print("Not a list")
            return None

        if node is None:
            return None

        df = self.df
        node_values = {}

        for value in values:
            try:
                node_values[value] = node[value]
            except IndexError:
                print(f"Node does not contain value: {value}")
                return None

        closest = None
        lowest = np.inf

        for index in range(len(df)):
            if df.index[index] == node.name:
                continue

            manhattan_distance = 0

            try:
                compare = df.iloc[index]
                for value in node_values:
                    compare_value = compare[value]
                    valid,_ = calculation.validate_number(compare_value)
                    if not valid:
                        print(_)
                        return None

                    manhattan_distance += abs(compare_value-node_values[value])
            except IndexError:
                return None

            if manhattan_distance < lowest:
                lowest = manhattan_distance
                closest = compare

        return closest

    def K_Nearest_Neighbour_Classification(self,values,main_value,node=None, k=1):
        if not isinstance(values, list):
            print("Not a list")
            return None

        if node is None:
            return None

        df = self.df
        node_values = {}
        collection = []

        for value in values:
            try:
                node_values[value] = node[value]
            except IndexError:
                print(f"Node does not contain value: {value}")
                return None

        closest = None
        lowest = np.inf

        for index in range(len(df)):
            if df.index[index] == node.name:
                continue

            manhattan_distance = 0

            try:
                compare = df.iloc[index]
                for value in node_values:
                    compare_value = compare[value]
                    valid, _ = calculation.validate_number(compare_value)
                    if not valid:
                        print(_)
                        return None

                    manhattan_distance += abs(compare_value - node_values[value])
            except IndexError:
                return None

            collection.append({compare[main_value]: {"compare": compare, "manhattan": manhattan_distance}})

        distances = sorted(collection, key=lambda item: next(iter(item.values()))["manhattan"])
        k_distances = distances[:k]
        rain_values = [float(next(iter(item))) for item in k_distances]

        highest = -np.inf
        for i in rain_values:
            if rain_values.count(i) > highest:
                highest = rain_values.count(i)
                closest = i

        return closest

    def Perceptron_Learning(self, target, row_index=0):
        df = self.df.copy()
        alpha = 0.2

        y = df[target].shift(periods=-row_index)

        scaled, means, stds = self.scale_feature(target)

        w = [0.0] * len(scaled.columns)

        for epoch in range(1000):
            mistakes = 0

            for index, row in scaled.iterrows():
                x = row.to_list()

                z = calculation.sigmoid(sum(
                    weight * xi
                    for weight, xi in zip(w, x)
                ))

                prediction = 1 if z > 0 else 0
                if pd.isna(y.loc[index]):
                    continue

                actual = int(y.loc[index])
                error = actual - prediction

                if error != 0:
                    mistakes += 1

                    for i in range(len(w)):
                        w[i] += alpha * error * x[i]

            if mistakes == 0:
                break

        self.w = w
        return w, means, stds

    def Predict(self,row,w=None):
        df = self.df
        if w is None:
            w = self.w

        x = row.to_list()

        z = sum(weight * xi for weight, xi in zip(w, x))

        prediction = 1 if z > 0 else 0

        return prediction