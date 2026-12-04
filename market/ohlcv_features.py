import pandas as pd

def convert(data,remove_first=False):
    df = pd.DataFrame(data, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    if remove_first:
        df = df.set_index("timestamp").iloc[:-1]
    else:
        df = df.set_index("timestamp")
    df.insert(5,"increase",0)

    for index in range(len(df)):
        # Increase check for previous candle
        try:
            previous = df.iloc[index-1]["close"]
        except KeyError:
            continue
        else:
            current = df.iloc[index]["close"]

            if previous < current:
                df.loc[df.index[index],"increase"] = 1

        # Increase check for past 5 candles

        past_five = df.iloc[index-5]

        try:
            previous = df.iloc[index - 1]["close"]
        except KeyError:
            continue
        else:
            current = df.iloc[index]["close"]

            if previous < current:
                df.loc[df.index[index], "increase"] = 1


        # Decreases check for past 5 candles

        # Bullish check for previous candle

        # Bullish check for previous 5 candles

    return df
