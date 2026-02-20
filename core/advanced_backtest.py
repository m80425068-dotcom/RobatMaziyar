import pandas as pd
import numpy as np


def run_advanced_backtest(df, initial_balance=1000, risk_percent=1):

    balance = initial_balance
    risk = risk_percent / 100
    equity_curve = []

    wins = 0
    losses = 0
    total_profit = 0
    total_loss = 0

    win_streak = 0
    loss_streak = 0
    max_win_streak = 0
    max_loss_streak = 0

    trades = []

    for i in range(50, len(df) - 5):

        signal = df["signal"].iloc[i]
        entry = df["close"].iloc[i]
        future = df["close"].iloc[i + 5]

        trade_result = 0

        if signal == "BUY":
            if future > entry:
                trade_result = 2
                wins += 1
                win_streak += 1
                loss_streak = 0
            else:
                trade_result = -1
                losses += 1
                loss_streak += 1
                win_streak = 0

        elif signal == "SELL":
            if future < entry:
                trade_result = 2
                wins += 1
                win_streak += 1
                loss_streak = 0
            else:
                trade_result = -1
                losses += 1
                loss_streak += 1
                win_streak = 0

        else:
            continue

        max_win_streak = max(max_win_streak, win_streak)
        max_loss_streak = max(max_loss_streak, loss_streak)

        pnl = balance * risk * trade_result
        balance += pnl

        if pnl > 0:
            total_profit += pnl
        else:
            total_loss += abs(pnl)

        trades.append(pnl)
        equity_curve.append(balance)

    equity_series = pd.Series(equity_curve)

    # Metrics
    total_trades = wins + losses
    winrate = (wins / total_trades * 100) if total_trades > 0 else 0
    profit_factor = (total_profit / total_loss) if total_loss > 0 else 0
    expectancy = (total_profit - total_loss) / total_trades if total_trades > 0 else 0

    # Max Drawdown
    roll_max = equity_series.cummax()
    drawdown = (equity_series - roll_max) / roll_max
    max_dd = drawdown.min() * 100 if not equity_series.empty else 0

    return {
        "equity_curve": equity_series,
        "final_balance": round(balance, 2),
        "total_trades": total_trades,
        "winrate": round(winrate, 2),
        "profit_factor": round(profit_factor, 2),
        "expectancy": round(expectancy, 2),
        "max_drawdown": round(max_dd, 2),
        "max_win_streak": max_win_streak,
        "max_loss_streak": max_loss_streak
    }
