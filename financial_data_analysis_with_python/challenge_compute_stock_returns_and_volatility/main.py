import pandas as pd
import numpy as np

# Hardcoded daily closing prices for three stocks over ten days
closing_prices = pd.DataFrame({
    'Stock_A': [100, 102, 101, 104, 106, 105, 107, 110, 108, 111],
    'Stock_B': [50, 51, 52, 53, 54, 56, 55, 57, 58, 60],
    'Stock_C': [200, 202, 203, 205, 207, 210, 208, 211, 213, 215]
})

#1. 计算每日收益率（Percentage Change）
daily_returns = closing_prices.pct_change()

#2. 【关键改动】去掉第一行的 NaN，再进行后续计算
daily_returns = daily_returns.dropna()

#3.计算平均每日收益率（Average Daily Return）
avg_returns = daily_returns.mean()

#4.计算波动率（Standard Deviation）
volatility = daily_returns.std()

#5.创建列表汇总 （Summary DataFrame）
summary =pd.DataFrame({
    'Average Return': avg_returns,
    'Volatility':volatility
})

print(summary)
