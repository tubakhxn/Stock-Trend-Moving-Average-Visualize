from data_generator import generate_price_series
from indicators import moving_average, align_moving_average
from visualization import plot_trend_animation

# Parameters
SERIES_LENGTH = 300
START_PRICE = 100.0
DRIFT = 0.05
VOLATILITY = 1.2
SHORT_WINDOW = 10
LONG_WINDOW = 30
SEED = 42
FPS = 30

# Generate price data
data = generate_price_series(
    length=SERIES_LENGTH,
    start_price=START_PRICE,
    drift=DRIFT,
    volatility=VOLATILITY,
    seed=SEED
)

# Compute moving averages
short_ma_raw = moving_average(data, SHORT_WINDOW)
long_ma_raw = moving_average(data, LONG_WINDOW)
short_ma = align_moving_average(short_ma_raw, SERIES_LENGTH, SHORT_WINDOW)
long_ma = align_moving_average(long_ma_raw, SERIES_LENGTH, LONG_WINDOW)

# Run visualization
plot_trend_animation(
    data,
    short_ma,
    long_ma,
    SHORT_WINDOW,
    LONG_WINDOW,
    fps=FPS
)
