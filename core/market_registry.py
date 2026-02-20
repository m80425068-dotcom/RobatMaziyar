class MarketRegistry:

    # لیست واحد ارزها (مرکزی برای کل پروژه)
    SYMBOLS = [
        "TONUSDT",
        "TRBUSDT",
        "TRXUSDT",
        "XRPUSDT",
        "PEPEUSDT",
        "MAYROUSDT",
        "BTCUSDT",
        "SOLUSDT",
        "ETHUSDT"
    ]

    # تایم‌فریم‌های استاندارد پروژه
    TIMEFRAMES = [
        "1m",
        "5m",
        "15m",
        "1h",
        "4h",
        "1d"
    ]

    DEFAULT_TIMEFRAME = "5m"

    @classmethod
    def get_symbols(cls):
        return cls.SYMBOLS

    @classmethod
    def get_timeframes(cls):
        return cls.TIMEFRAMES

    @classmethod
    def get_default_timeframe(cls):
        return cls.DEFAULT_TIMEFRAME
