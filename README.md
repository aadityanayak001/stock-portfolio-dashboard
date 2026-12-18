# Stock Portfolio Dashboard
 
This is a small project I made while learning Python and pandas. It downloads real prices for a few Indian stocks and puts the main risk and return numbers on one page, so I can compare them without opening five different charts.
 
I used docs, tutorials and an AI assistant to understand the concepts and fix errors while building it. The choice of stocks, the charts and the assumptions are mine.
 
![dashboard](dashboard.png)
 
## The stocks I picked
 
- **SILVERBEES.NS**: an ETF that follows the price of silver
- **BAJAJHFL.NS**: Bajaj Housing Finance
- **SUZLON.NS**: Suzlon Energy
 
I wanted a mix that behaves differently, not three similar companies. Bajaj Housing Finance was listed later than the others, so its lines start later on the charts. That is expected, not a bug.
 
## What the dashboard shows
 
1. **Growth of 1 rupee**: what ₹1 invested on day one would be worth today
2. **30-day rolling volatility**: how bumpy each stock was recently
3. **Drawdown**: how far each stock is below its highest price so far
4. **Correlation heatmap**: how much the stocks move together
5. **Risk vs return**: each stock plotted by its volatility and its yearly return
 
The code also prints a small table with return, volatility, Sharpe ratio and max drawdown for each stock.
 
## The ideas behind the numbers
 
### Volatility
 
Volatility is how much a stock's price jumps around. Two stocks can both end the year up 10%, but one can climb slowly and the other can swing up and down all year. The second one has higher volatility.
 
I calculate it as the standard deviation of daily returns, then multiply by the square root of 252 to turn it into a yearly number. There are about 252 trading days in a year. It is the square root and not 252 itself, because daily ups and downs partly cancel each other out over time.
 
The rolling version only looks at the last 30 days at each point, so you can see calm and stormy periods instead of one number for everything.
 
### Correlation
 
Correlation tells you whether two stocks move together. It goes from -1 to +1.
 
- Close to +1: they tend to go up and down together
- Close to 0: no real link
- Close to -1: when one goes up, the other tends to go down
 
It matters because owning two stocks that always fall together does not protect you much. I calculated it on daily returns, not on prices. Prices usually trend upward over the years, so two unrelated stocks can look connected just because both went up.
 
### Sharpe ratio
 
The Sharpe ratio asks whether the return was worth the risk. The formula is:
 
```
Sharpe = (yearly return - risk-free rate) / volatility
```
 
The top part is the extra return over a safe option. The bottom part is the risk taken to get it. If two stocks both gave 20% but one was twice as bumpy, the calmer one has the better Sharpe ratio. A negative Sharpe means the stock earned less than the safe option.
 
### Why I used 7% as the risk-free rate
 
The risk-free rate is what you could earn with almost no risk. In India, that is roughly the interest on government bonds or a bank fixed deposit. I took 7% because it is close to those rates in recent years, and it is easy to change. This is an assumption, not an exact figure. If you use a different number, the Sharpe ratios will change, so check what government bonds are paying when you run it. It is the `risk_free` line in the code.
 
## What I noticed
 
Here is what the summary table gave me (yearly figures, data from 2023-01-01 up to the day I ran it):
 
| Stock | Return | Volatility | Sharpe | Max drawdown |
|---|---|---|---|---|
| BAJAJHFL.NS | -28% | 29% | -1.23 | -60% |
| SILVERBEES.NS | 21% | 37% | 0.38 | -61% |
| SUZLON.NS | 34% | 44% | 0.62 | -60% |
 
- **Suzlon had the best return and the highest volatility.** It was also the bumpiest of the three at 44%, so the extra return came with extra risk. It still had the best Sharpe ratio (0.62), which means the return was worth the risk, at least over this period.
- **Bajaj Housing Finance was the calmest (29% volatility) but the worst result.** A negative return and a Sharpe of -1.23 means it did worse than my 7% safe option by a long way. It also has much less history than the other two, so its yearly numbers are based on a shorter period and could look different with more data.
- **Silver was more volatile than I would have guessed for an ETF.** 37% is closer to Suzlon than to Bajaj. On the drawdown chart it stayed near its highs for a long stretch, then fell hard near the end.
- **All three had a max drawdown of about 60%.** Even Suzlon, with the best return, was at some point 60% below its peak. That was the main thing I took from this: return alone hides how rough the ride was.
- **Correlation:** Bajaj Housing Finance and Suzlon moved together the most (0.40), which is still only a mild link. Silver was barely connected to either of them: 0.07 with Bajaj and 0.10 with Suzlon. So silver is the one that adds the most diversification, and the Silver and Bajaj pair (0.07) is the best combination for spreading risk.
 
## Note
 
This is a learning project, not financial advice.