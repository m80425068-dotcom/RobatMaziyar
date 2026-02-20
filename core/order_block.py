def detect_order_blocks(df):

    bullish_ob = []
    bearish_ob = []

    for i in range(5, len(df)-1):

        # Bullish OB → آخرین کندل نزولی قبل از حرکت صعودی قوی
        if (
            df["close"].iloc[i] < df["open"].iloc[i] and
            df["close"].iloc[i+1] > df["high"].iloc[i]
        ):
            bullish_ob.append(df.iloc[i])

        # Bearish OB → آخرین کندل صعودی قبل از ریزش
        if (
            df["close"].iloc[i] > df["open"].iloc[i] and
            df["close"].iloc[i+1] < df["low"].iloc[i]
        ):
            bearish_ob.append(df.iloc[i])

    return bullish_ob, bearish_ob
