import numpy as np

def moving_average(series, window):
    """
    Compute moving average for a given series and window size.
    Returns a numpy array of moving averages.
    """
    if window < 1:
        raise ValueError("Window size must be >= 1")
    return np.convolve(series, np.ones(window)/window, mode='valid')


def align_moving_average(ma, length, window):
    """
    Align moving average to original series length for plotting.
    Pads the beginning with NaN.
    """
    pad = np.full(window-1, np.nan)
    return np.concatenate([pad, ma])
