# vim: expandtab tabstop=4 shiftwidth=4

from numpy import ndarray

import matplotlib.pyplot as plt

def plot_complex(*args, **kwargs) -> None:
    '''
    Plots complex data in the complex plane.

    Parameters
    ----------
    args: array_like
        The complex arrays to plot
    kwargs: dict
        Parameters passed through to plt.plot().

    Notes
    -----
    In a Python script, call matplotlib.pyplot.show() after this
    function to display the plot. In Jupyter notebooks, plots
    generally display automatically.
    '''
    plotargs = []

    for arg in args:
        if type(arg) is ndarray:
            plotargs.append(arg.real)
            plotargs.append(arg.imag)
        else:
            plotargs.append(arg)

    plt.plot(*plotargs, **kwargs)


def plotc(*args, **kwargs) -> None:
    '''
    An alias of plot_complex().
    '''
    return plot_complex(*args, **kwargs)
