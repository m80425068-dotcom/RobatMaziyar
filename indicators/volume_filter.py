"""
این فایل بررسی می‌کند که آیا حجم فعلی بالاتر از میانگین حجم است یا نه
هدف: جلوگیری از سیگنال فیک در حجم پایین
"""

def volume_confirmation(df, window=20):
    df['volume_mean'] = df['volume'].rolling(window=window).mean()
    df['volume_confirmed'] = df['volume'] > df['volume_mean']
    return df
