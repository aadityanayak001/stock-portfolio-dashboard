import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

stock_list=["SILVERBEES.NS","BAJAJHFL.NS","SUZLON.NS"]
result = yf.download(stock_list, start="2023-01-01", auto_adjust= True)
price= result["Close"]
price = price.dropna(how="all")
# print(price.head())
# print(price.tail())
# print(price.shape)
# print(price.isna().sum())
#print(price)

returns = price.pct_change(fill_method=None)
#print(returns)

growth= price/price.bfill().iloc[0]
# print(growth)

volatility = returns.std() * np.sqrt(252)
rolling_vol = returns.rolling(30).std() * np.sqrt(252)
corr = returns.corr()
print(corr)
drawdown = price / price.cummax() - 1
max_drawdown = drawdown.min()

years = returns.count() / 252
annual_return = growth.iloc[-1] ** (1 / years) - 1
risk_free = 0.07                     
sharpe = (annual_return - risk_free) / volatility

summary = pd.DataFrame({
    "Return": annual_return,
    "Volatility": volatility,
    "Sharpe": sharpe,
    "Max Drawdown": max_drawdown,
})

print(summary.round(2))

fig, axes = plt.subplots(2, 3, figsize=(16, 9))

for stock in growth.columns:
    axes[0, 0].plot(growth.index, growth[stock], label=stock)
axes[0, 0].set_title("Growth of 1 rupee invested")
axes[0, 0].tick_params(axis="x", labelsize=6)
axes[0, 0].legend()

for stock in rolling_vol.columns:
    axes[0, 1].plot(rolling_vol.index, rolling_vol[stock], label=stock)
axes[0, 1].set_title("30-day rolling volatility")
axes[0, 1].tick_params(axis="x", labelsize=6)
axes[0, 1].legend()

for stock in drawdown.columns:
    axes[0, 2].plot(drawdown.index, drawdown[stock], label=stock, linewidth= 1, alpha =.8)
axes[0, 2].set_title("Drawdown from previous peak")
axes[0, 2].tick_params(axis="x", labelsize=6)
axes[0, 2].legend()


axes[1, 0].imshow(corr, cmap="RdYlGn", vmin=-1, vmax=1)
axes[1, 0].set_xticks(range(len(corr)))
axes[1, 0].set_yticks(range(len(corr)))
axes[1, 0].set_xticklabels(corr.columns, rotation=45)
axes[1, 0].set_yticklabels(corr.columns)
for i in range(len(corr)):
    for j in range(len(corr)):
        axes[1, 0].text(j, i, round(corr.iloc[i, j], 2), ha="center", va="center")
axes[1, 0].set_title("Correlation of daily returns")

for stock in summary.index:
    axes[1, 1].scatter(summary.loc[stock, "Volatility"], summary.loc[stock, "Return"])
    axes[1, 1].annotate(stock, (summary.loc[stock, "Volatility"], summary.loc[stock, "Return"]))
axes[1, 1].set_xlabel("Volatility")
axes[1, 1].set_ylabel("Return")
axes[1, 1].set_title("Risk vs return")


axes[1, 2].axis("off")
# axes[1, 2].text(0, 0.5, summary.round(2).to_string(), fontfamily="monospace")
# axes[1, 2].set_title("Summary")

plt.tight_layout()
plt.show()