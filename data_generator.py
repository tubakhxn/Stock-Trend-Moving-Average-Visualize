import numpy as np

def generate_price_series(length=300, start_price=100.0, drift=0.05, volatility=1.0, seed=None):
    """
    Generate a realistic stock price time series using random walk with drift and volatility.
    Returns a numpy array of prices.
    """
    if seed is not None:
        np.random.seed(seed)
    returns = np.random.normal(loc=drift/length, scale=volatility/np.sqrt(length), size=length)
    price = np.zeros(length)
    price[0] = start_price
    for t in range(1, length):
        price[t] = price[t-1] * (1 + returns[t])
    return price
