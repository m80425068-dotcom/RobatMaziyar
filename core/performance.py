import pandas as pd


def calculate_equity_curve(df, initial_balance=1000, risk=0.01):

    balance = initial_balance
    equity_curve = []

    for i in range(50, len(df) - 5):

        signal = df["signal"].iloc[i]
        entry = df["close"].iloc[i]
        future = df["close"].iloc[i + 5]

        if signal == "BUY":
            if future > entry:
                balance += balance * risk * 2
            else:
                balance -= balance * risk

        elif signal == "SELL":
            if future < entry:
                balance += balance * risk * 2
            else:
                balance -= balance * risk

        equity_curve.append(balance)

    return pd.Series(equity_curve)


def calculate_max_drawdown(equity_curve):

    roll_max = equity_curve.cummax()
    drawdown = (equity_curve - roll_max) / roll_max
    max_dd = drawdown.min()

    return round(max_dd * 100, 2)
