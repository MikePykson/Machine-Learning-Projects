# Keep note this will also be used as a learning script with notes attached to everything
# So that I may better understand ccxt
from market.numeric_validation import validate_number
from market.ohlcv_validation import Config
import pandas as pd
from datetime import datetime
from market.exchange import exchange
from market.settings import RAW_DATA, CLEAN_DATA
from pathlib import Path
import ccxt

filename = False

# Exchange is the broker so kraken,alpaca ect
VALID_SYMBOLS = exchange.symbols
VALID_TIMEFRAMES = [i for i in exchange.timeframes]

class MarketError(Exception):
    def __init__(self, problems):
        self.problems = list(problems)
        super().__init__("\n".join(self.problems))

def repeat_ohlcv_data():
    while True:
        c = input("Enter Coin: ")
        if c in VALID_SYMBOLS:
            break
    while True:
        t = input("Enter Timeframe: ")
        if t in VALID_TIMEFRAMES:
            break
    while True:
        try:
            x,l = validate_number(int(input("Enter Limit: ")))
            if x:
                break
        except ValueError:
            pass
    return ohlcv_data(c,t,int(l))

def ohlcv_data(coin,timeframe,limit=1,since=None):
    # Optional UTC timestamp (milliseconds). Existing 3-argument calls still work.
    if coin not in VALID_SYMBOLS:
        raise MarketError([f"Invalid symbol {coin}"])
    if timeframe not in VALID_TIMEFRAMES:
        raise MarketError([f"Invalid timeframe {timeframe}"])
    x, reason = validate_number(limit)
    if not x:
        raise MarketError([reason])

    exchange = ccxt.coinbaseexchange({
        "enableRateLimit": True
    })

    timeframe_ms = exchange.parse_timeframe(timeframe) * 1000

    # Start far enough back to collect the requested candles
    since = exchange.milliseconds() - (limit + 500) * timeframe_ms

    candles = []

    while len(candles) < limit + 500:
        batch = exchange.fetch_ohlcv(coin,timeframe,since=since,limit=300)

        if not batch:
            break

        candles.extend(batch)

        # Move to the candle immediately after the last one
        next_since = batch[-1][0] + timeframe_ms

        if next_since <= since:
            break

        since = next_since

        # Stop when reaching current time
        if since >= exchange.milliseconds():
            break


    return candles

def closed_candles(coin, timeframe, limit):
    return ohlcv_data(coin,timeframe,limit+1)[:-1]

def file_convert(data, output_name=None):
    # Optional filename avoids overwriting another feature's raw CSV.
    file = {"timestamp":[],"open":[],"high":[],"low":[],"close":[],"volume":[]}
    for raw in data:
        file["timestamp"].append(datetime.strftime(pd.to_datetime(raw[0],unit="ms",utc=True),"%Y-%m-%dT%H:%M:%SZ"))
        file["open"].append(raw[1])
        file["high"].append(raw[2])
        file["low"].append(raw[3])
        file["close"].append(raw[4])
        file["volume"].append(raw[5])

    RAW_DATA.mkdir(parents=True, exist_ok=True)
    if output_name is not None:
        # Write chart files inside raw_data/, never elsewhere.
        path = RAW_DATA / Path(output_name).name
    elif filename:
        path = RAW_DATA / input("Enter file name: ")
    else:
        path = RAW_DATA / "ohlcv.csv"

    df = pd.DataFrame(file)
    df.to_csv(path, index=False)

    return path

if __name__ == "__main__":
    try:
        ohlcv = closed_candles("BTC/USD","1m",15)
        file_convert(ohlcv,"closed_candle_date")
    except MarketError as error:
        print(error)