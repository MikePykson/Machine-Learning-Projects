from market import market_data, ohlcv_features as mplfinance_data_converter
import mplfinance as mpf
import pandas as pd

COIN = "BTC/USD"
STOP_PCT = 0.02      # stop loss distance below the signal candle's low
RR = 0.55             # take profit as a multiple of risk
WICK_RATIO = 0.2     # body must be smaller than the lower wick * this
FEE = 0.001          # round-trip fee as a fraction of price (adjust for your exchange)

data = market_data.ohlcv_data(COIN, "1m", 100)
df = mplfinance_data_converter.convert(data, False)

highs = df["high"].values
lows = df["low"].values

total = {"Signals": 0, "Positive": 0, "Negative": 0, "Unresolved": 0}
results = []         # result of each resolved trade, in units of risk (R)
signal_indexes = []

def check(close, low, index):
    stop_loss = low * (1 - STOP_PCT)
    risk = close - stop_loss
    take_profit = close + risk * RR
    fee_in_r = (close * FEE) / risk   # fees expressed in units of risk

    for i in range(index + 1, len(df)):
        # Stop checked first: if both levels hit in one candle,
        # we can't know the order, so assume the worst case.
        if lows[i] <= stop_loss:
            return "Negative", -1 - fee_in_r
        if highs[i] >= take_profit:
            return "Positive", RR - fee_in_r

    return "Unresolved", None


def main():
    for index in range(len(df)):
        candle = df.iloc[index]
        open_ = candle["open"]
        low = candle["low"]
        close = candle["close"]

        body = abs(close - open_)
        lower_wick = min(open_, close) - low

        if body < lower_wick * WICK_RATIO:
            total["Signals"] += 1
            signal_indexes.append(index)

            outcome, r = check(close, low, index)
            total[outcome] += 1
            if r is not None:
                results.append(r)

if __name__ == "__main__":
    main()
    print(total)
    resolved = total["Positive"] + total["Negative"]
    if resolved:
        print(f"Win rate: {total['Positive'] / resolved:.1%}")
        print(f"Expectancy: {sum(results) / resolved:.3f} R per trade (after fees)")
        print(f"Break-even win rate needed: {1 / (1 + RR):.1%}")

    # Plot with signals marked
    def marker():
        markers = pd.Series(float("nan"), index=df.index)
        for i in signal_indexes:
            markers.iloc[i] = df["low"].iloc[i] * 0.999

        if signal_indexes:
            add = mpf.make_addplot(markers, type="scatter", marker="^", markersize=50, color="blue")
            mpf.plot(df, type="candle", addplot=add)
        else:
            mpf.plot(df, type="candle")

    #marker()