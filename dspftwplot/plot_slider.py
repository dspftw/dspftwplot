# vim: expandtab tabstop=4 shiftwidth=4

from ipywidgets import interact
from ipywidgets.widgets import IntSlider

import matplotlib.pyplot as plt
from numpy import arange, isrealobj

from .exceptions import DSPFTWPlottingException

def plot_slider(*args, **kwargs) -> None:
    '''
    Plot the input, displaying one plot per column and giving a slider to change
    which column is being displayed.  The type of plot used depends on the inputs.

    Parameters
    ----------
    args: real or complex ndarray(s) and possibly a str
        The real or complex data with multiple columns as well as possibly a formatting
        string. The string is for plotting parameters such as "r*-" which means
        plot it with a red line, marking the points with stars and connecting
        the stars.
        This plot will handle only a single set of inputs such as:
        Y
        X,Y
        Y,"<format>"
        X,Y,"<format>"
        where X and Y have the same size
    kwargs: dict
        Parameters passed through to plt.Figure.plot()

        If Y is complex and given alone then this will be plotted in the 2D plane.
        If Y is complex and X is given then X must be real and this is plotted in 3D.

    Notes
    -----
    This function uses ipywidgets to display an interactive slider
    and is intended for use in a Jupyter notebook with widget support.
    It is not designed to provide an interactive slider in an
    ordinary Python script.
    '''

    # Check to make sure the inputs have the same number of columns
    num_cols = []
    data_idx = []
    str_idx = []
    frmt_str = "-"

    for idx, arg in enumerate(args):
        if type(arg) is not str:
            if len(arg.shape) != 2:
                raise DSPFTWPlottingException(
                    f"Input array {idx} (argument {arg}) is not a 2D input array"
                )
            num_cols.append(arg.shape[1])
            data_idx.append(idx)
        else:
            frmt_str = arg
            str_idx.append(idx)

    # Check that all the number of columns are the same
    if len(set(num_cols)) > 1:
        raise DSPFTWPlottingException("Not all the input arrays have the same number of columns")

    # Figure out the number of input arrays
    num_inputs = len(data_idx)

    # Plot the columns using the ipywidget
    def plot_funct(col_num):
        fig = plt.gcf()
        if num_inputs == 1:
            if isrealobj(args[0]):
                x = arange(args[0].shape[0])
                y = args[0][:, col_num]
                z = None
            else:
                x = args[0][:, col_num].real
                y = args[0][:, col_num].imag
                z = None
        else:
            if isrealobj(args[1]):
                x = args[0][:, col_num]
                y = args[1][:, col_num]
                z = None
            else:
                x = args[0][:, col_num]
                y = args[1][:, col_num].real
                z = args[1][:, col_num].imag
        if len(fig.get_axes()) == 0:
            if z is None:
                ax, = plt.plot(x, y, frmt_str, **kwargs)
            else:
                ax = plt.axes(projection="3d")
                ax.plot3D(x, y, z, frmt_str, **kwargs)
        else:
            ax = fig.gca()
            ln = ax.get_lines()
            if z is None:
                ln[0].set_data(x, y)
            else:
                ln[0].set_data_3d(x, y, z)
            ax.relim()
            ax.autoscale_view(True, True, True)
        fig.canvas.draw()

    interact(plot_funct, col_num = IntSlider(value=0, min=0, max=num_cols[0]-1, step=1))



def plots(*args, **kwargs) -> None:
    '''
    An alias of plot_slider().
    '''
    return plot_slider(*args, **kwargs)
