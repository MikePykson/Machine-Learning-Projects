import pathlib
import sys

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))  # lets `ml` import no matter where the script is run from

from ml.dataset_loader import Config
from ml.visualization import graph_two_dimensional
from ml.supervised.algorithms import Algorithm
from ml.numerics import sigmoid

EXAMPLES = PROJECT_ROOT / "data" / "examples"
data = [
    EXAMPLES / "food_delivery_training_data.csv",
    EXAMPLES / "rain_training_data.csv",
    EXAMPLES / "movie_training_data.csv",
]
target = ["late","rained","busy"]
x = 0  # 0 = food delivery, 1 = rain, 2 = movie

config = Config(data[x])
data = config.data
algorithm = Algorithm(data)
unknown = data.iloc[-1]
features = [col for col in data.columns if col != target[x]]


if __name__ == "__main__":
    w, means, stds = algorithm.Perceptron_Learning(target[x])
    predict = algorithm.Predict(unknown,w)

    print(sigmoid(unknown[features[0]]*w[1] + unknown[features[1]]*w[2]))

    graph_two_dimensional(data,means,stds,target[x],w)
