from market.market_data import ohlcv_data
from market.ohlcv_features import convert
from ml.supervised.algorithms import Algorithm
from ml.numerics import require_number
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt


def training_data(x,ratio,timeframe):
    if not isinstance(ratio,list):
        return None, None
    else:
        if len(ratio) > 2:
           return None, None

    validate = ratio.copy()
    validate.append(x)
    require_number(validate,False,False)

    now = pd.to_datetime(datetime.now(), utc=True)
    separate = now

    dummy = x/sum(ratio)
    training_amount = round(dummy*ratio[0])
    simulate_amount = round(dummy*ratio[1])

    ohlcv_timeframe = ""

    if timeframe == "minute":
        ohlcv_timeframe = "1m"
        separate = separate - timedelta(minutes=x)
    elif timeframe == "hour":
        ohlcv_timeframe = "1h"
        separate = separate - timedelta(hours=x)
    elif timeframe == "day":
        ohlcv_timeframe = "1d"
        separate = separate - timedelta(days=x)

    a = ohlcv_data("BTC/USD",ohlcv_timeframe,training_amount,int(separate.timestamp()*1000))
    b = ohlcv_data("BTC/USD",ohlcv_timeframe,simulate_amount)
    _training_data = convert(a)
    _simulate_data = convert(b)

    return _training_data, _simulate_data

def graph(random_scores,results):

    plt.hist(random_scores, bins=30)
    plt.axvline(
        results["Correct"].mean(),
        color="red",
        linestyle="--",
        label="Model accuracy"
    )

    plt.xlabel("Accuracy")
    plt.ylabel("Number of shifts")
    plt.legend()
    plt.show()

def score_model(algorithm,weights,df,target):
    feature = df[target].shift(-1)
    dataframe = df.drop(columns="increase")

    results = {
        "Correct": 0,
        "Incorrect": 0,
        "Accuracy": 0.0
    }

    for timestamp,row in dataframe.iterrows():
        prediction = algorithm.Predict(row,weights)
        actual = feature.loc[timestamp]

        if prediction == actual:
            results["Correct"] += 1
        else:
            results["Incorrect"] += 1

    results["Accuracy"] = round(results["Correct"]/(results["Correct"]+results["Incorrect"]),4)*100

    return results


def main():
    training, simulate = training_data(10000, [3, 1], "minute")
    #training.to_csv("data/market/training_data.csv")
    #simulate.to_csv("data/market/simulate_data.csv")
    #training = pd.read_csv("data/market/training_data.csv", index_col="timestamp")
    #simulate = pd.read_csv("data/market/simulate_data.csv", index_col="timestamp")

    # Train the perceptron
    algorithm = Algorithm(training)
    w, means, stds = algorithm.Perceptron_Learning("increase", 1)

    # Evaluate predictions
    results = score_model(algorithm,w,simulate,"increase")
    print(results)
    print(*[a for a in training.columns])
    print(f"Weights: {w}")


if __name__ == "__main__":
    #mpf.plot(df,type="candle")
    main()