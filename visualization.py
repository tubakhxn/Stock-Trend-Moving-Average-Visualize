import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

PROFESSIONAL_COLORS = {
    'price': '#1f77b4',      # Bright blue
    'short_ma': '#ff7f0e',  # Contrasting orange
    'long_ma': '#2ca02c',   # Softer green
    'buy': '#00cc44',       # Signal green
    'sell': '#cc0033',      # Signal red
}


def plot_trend_animation(price, short_ma, long_ma, short_window, long_window, fps=30):
    length = len(price)
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('white')

    # Initial plot
    price_line, = ax.plot([], [], color=PROFESSIONAL_COLORS['price'], label='Price', linewidth=2)
    short_ma_line, = ax.plot([], [], color=PROFESSIONAL_COLORS['short_ma'], label=f'Short MA ({short_window})', linewidth=1.5)
    long_ma_line, = ax.plot([], [], color=PROFESSIONAL_COLORS['long_ma'], label=f'Long MA ({long_window})', linewidth=1.5)
    buy_scatter = ax.scatter([], [], color=PROFESSIONAL_COLORS['buy'], marker='^', s=60, label='Buy Signal', zorder=5)
    sell_scatter = ax.scatter([], [], color=PROFESSIONAL_COLORS['sell'], marker='v', s=60, label='Sell Signal', zorder=5)

    ax.set_title('Stock Trend + Multi Moving Average', fontsize=16, fontweight='bold')
    ax.set_xlabel('Time Step', fontsize=13)
    ax.set_ylabel('Price', fontsize=13)
    ax.grid(True, linestyle='--', alpha=0.3)
    ax.legend(loc='upper left', fontsize=12)

    # Set axis limits
    ax.set_xlim(0, length)
    ax.set_ylim(np.nanmin(price)*0.98, np.nanmax(price)*1.02)

    # Precompute crossover signals
    buy_signals, sell_signals = [], []
    for i in range(1, length):
        if np.isnan(short_ma[i-1]) or np.isnan(long_ma[i-1]):
            continue
        # Buy: short MA crosses above long MA
        if short_ma[i-1] < long_ma[i-1] and short_ma[i] >= long_ma[i]:
            buy_signals.append(i)
        # Sell: short MA crosses below long MA
        if short_ma[i-1] > long_ma[i-1] and short_ma[i] <= long_ma[i]:
            sell_signals.append(i)

    def animate(frame):
        end = frame + 1
        price_line.set_data(np.arange(end), price[:end])
        short_ma_line.set_data(np.arange(end), short_ma[:end])
        long_ma_line.set_data(np.arange(end), long_ma[:end])

        # Signal highlights
        buy_x = [i for i in buy_signals if i < end]
        buy_y = [price[i] for i in buy_x]
        sell_x = [i for i in sell_signals if i < end]
        sell_y = [price[i] for i in sell_x]
        buy_scatter.set_offsets(np.c_[buy_x, buy_y])
        sell_scatter.set_offsets(np.c_[sell_x, sell_y])

        return price_line, short_ma_line, long_ma_line, buy_scatter, sell_scatter

    ani = animation.FuncAnimation(
        fig, animate, frames=length, interval=1000/fps, blit=True, repeat=False
    )
    plt.tight_layout()
    plt.show()
