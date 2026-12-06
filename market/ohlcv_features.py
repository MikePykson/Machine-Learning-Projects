import pandas as pd
from market.market_data import ohlcv_data

def convert(data,remove_first=False):
    df = data_setup(data,remove_first)

    for index in range(len(df)):
        # Increase check for previous candle
        try:
            previous = df.iloc[index - 1]["close"]
            past_five = df.iloc[index - 5]["close"]
        except KeyError:
            continue
        else:
            current = df.iloc[index]["close"]
            current_candle = df.iloc[index]

            if current > current_candle["open"]:
                df.loc[df.index[index], "bullish"] = 1
            else:
                df.loc[df.index[index], "bearish"] = 1

            body_size = current - current_candle["open"]
            df.loc[df.index[index], "body_size"] = body_size

            if previous < current:
                df.loc[df.index[index], "past_five_increase"] = 1
            elif previous > current:
                df.loc[df.index[index], "past_five_decrease"] = 1

            if previous < current:
                df.loc[df.index[index], "increase"] = 1

    df = df.fillna(0)
    return df

def data_setup(data,remove_first=False):
    df = pd.DataFrame(data, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    if remove_first:
        df = df.set_index("timestamp").iloc[:-1]
    else:
        df = df.set_index("timestamp")
    df.insert(5,"increase",0)

    return df

def new_convert(data,remove_first=False):
    reference_df = data_setup(data,remove_first)
    new = pd.DataFrame(index=reference_df.index,columns=None)


    for index in range(len(reference_df)):
        # Increase check for previous candle
        try:
            previous = reference_df.iloc[index - 1]["close"]
            past_five = reference_df.iloc[index - 5]["close"]
        except KeyError:
            continue
        else:
            current = reference_df.iloc[index]["close"]
            current_candle = reference_df.iloc[index]

            if current > current_candle["open"]:
                new.loc[new.index[index], "bullish"] = 1
            else:
                new.loc[new.index[index], "bearish"] = 1

            body_size = current-current_candle["open"]
            new.loc[new.index[index], "body_size"] = body_size

            if previous < current:
                new.loc[new.index[index], "past_five_increase"] = 1
            elif previous > current:
                new.loc[new.index[index], "past_five_decrease"] = 1

            if previous < current:
                new.loc[new.index[index], "increase"] = 1

    return new




if __name__ == "__main__":
    from market_data import file_convert
    a = new_convert(ohlcv_data("BTC/USD","1m",10))
    a.head().to_csv("data.csv")