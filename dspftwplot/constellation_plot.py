from numpy import all as np_all
from numpy import arange, ceil, isfinite, log2, ndarray, sqrt
from matplotlib import pyplot as plt

from dspftw import vector_power

def constellation_plot(constellation: ndarray, binary_mode: int=0, scale: int=100) -> ndarray:
    """
    Plots symbol numbers at corresponding constellation points

    Parameters
    ----------
    constellation:
       QAM constellation as a row numpy array vector of complex numbers
    binary_mode:
       Mode for printing symbols: 0 = decimals (default), 1 = binary
    scale:
       Size of characters on plot (default 100)

    Returns power normalized constellation as a numpy array
    """

    # Ensure constellation is a 1-dimensional complex array
    con = constellation.flatten().astype(complex)

    # Constellation size
    con_size = len(con)

    # Check Parameters
    # Constellations must contain at least 1 element
    if con_size < 1:
        raise ValueError("constellation_plot constellation size must be at least 1")

    # If user provided mode, then it must be 0 or 1
    if binary_mode not in (0, 1):
        raise ValueError("constellation_plot binary_mode must be 0 or 1")

    # If user provided sceale, then it must be nonnegative
    if scale < 0:
        raise ValueError("constellation_plot scale must be nonnegative")

    # Reject NaN and infinite constellation values
    if not np_all(isfinite(con)):
        raise ValueError(
            "constellation_plot constellation must contain only finite values"
        )

    # Check power before plotting
    power = vector_power(con)

    if power == 0:
        raise ValueError("constellation_plot cannot normalize a zero power constellation")

    # Number of bits per symbol
    bps = ceil(log2(con_size)).astype(int)

    # Plotting logic
    plt.suptitle(f"Scatterplot of {con_size}-point constellation")
    size = 1

    for k in arange(0, con_size):
        # Determine plot scale

        # Decimal Mode
        if binary_mode == 0:
            txt = f"${k}$"
            size = scale * len(str(k))

        # Binary Mode
        else: # elif binary_mode == 1:
            size = scale * bps
            txt = f"${k:0{bps}b}$"

        plt.scatter(con[k].real, con[k].imag, s=size, marker=txt, c='k')

    plt.show()

    # Return power normalized constellation
    return (con / sqrt(power)).flatten()

def conplot(*args, **kwargs) -> ndarray:
    '''
    Alias for constellation_plot.
    '''
    return constellation_plot(*args, **kwargs)
