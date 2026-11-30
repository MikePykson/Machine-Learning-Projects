from ml.dataset_loader import Config
from ml.visualization import graph_two_dimensional
from ml.supervised.algorithms import Algorithm
from ml.numerics import sigmoid

data = ["data/examples/food_delivery_training_data.csv","data/examples/rain_training_data.csv","data/examples/movie_training_data.csv"]
target = ["late","rained","busy"]
x = 0

config = Config(data[x])
data = config.data
algorithm = Algorithm(data)
unknown = data.iloc[-1]


if __name__ == "__main__":
    w, means, stds = algorithm.Perceptron_Learning(target[x])
    predict = algorithm.Predict(unknown,w)

    print(sigmoid(unknown["distance_km"]*w[1] + unknown["traffic_level"]*w[2]))

    graph_two_dimensional(data,means,stds,target[x],w)
