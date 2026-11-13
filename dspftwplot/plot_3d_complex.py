import matplotlib.pyplot as plt
from numpy import arange, iscomplexobj, isrealobj, ndarray

from .exceptions import DSPFTWPlottingException

def plot_3d_complex(*args, **kwargs) -> plt.Figure:
    '''
    Plots complex data in a 3D space (time vs complex plane).

    Parameters
    ----------
    args: real and complex ndarray(s) and possibly str(s)
        The complex data along with possibly time as well as formatting string(s)
        You may pair a real array with a complex one if you would like the real
        values to be displayed on the "time" axis.  The strings are for plotting
        parameters such as "r*-" which means plot it with a red line, marking the
        points with stars and connecting the stars.
    kwargs: dict
        Parameters passed through to the Matplotlib 3D plot method.

    Returns
    -------
    matplotlib.figure.Figure
        The figure containing the 3D plot.

    Notes
    -----
    In a Python script, call matplotlib.pyplot.show() after this
    function to display the plot. In Jupyter notebooks, plots
    generally display automatically.
    '''

    if not args:
        raise DSPFTWPlottingException(
            "plot_3d_complex requires at least one complex array"
        )

    # Check the input parameters in args to make sure that they're valid
    num_strs = 0
    num_reals = 0
    num_cplxs = 0
    for idx, arg in enumerate(args):
        if isinstance(arg, str):
            num_strs += 1
        elif isinstance(arg, ndarray) and isrealobj(arg):
            if arg.ndim not in (1, 2):
                raise DSPFTWPlottingException(
                    f"Input number {idx} must be a 1D or 2D array"
                )
            num_reals += 1
        elif isinstance(arg, ndarray) and iscomplexobj(arg):
            if arg.ndim not in (1, 2):
                raise DSPFTWPlottingException(
                    f"Input number {idx} must be a 1D or 2D array"
                )
            num_cplxs += 1
        else:
            raise DSPFTWPlottingException(f"Input number {idx} (argument {arg}) is not a valid input argument")

    if num_reals > num_cplxs:
        raise DSPFTWPlottingException("Too many real arguments were given.  You must have 1 complex argument for each real argument")

    if num_strs > num_cplxs:
        raise DSPFTWPlottingException("Too many formatting arguments were given.  You must have 1 complex argument for each formatting argument")

    # Check the order of the arguments to make sure they're valid
    for kdx in range(len(args)):  # pylint: disable=consider-using-enumerate
        if isinstance(args[kdx], str):
            if kdx == 0:
                raise DSPFTWPlottingException(f"A complex argument must precede the formatting argument {args[kdx]}")

            if not iscomplexobj(args[kdx-1]):
                raise DSPFTWPlottingException(f"A complex argument must precede the formatting argument {args[kdx]}")

        if isinstance(args[kdx], ndarray) and isrealobj(args[kdx]):
            if kdx == len(args) - 1:
                raise DSPFTWPlottingException(f"A complex argument must follow the real argument {args[kdx]}")

            if not iscomplexobj(args[kdx+1]):
                raise DSPFTWPlottingException(f"A complex argument must follow the real argument {args[kdx+1]}")

            if args[kdx].shape[0] != args[kdx+1].shape[0]:
                raise DSPFTWPlottingException(
                    "Time and complex signal arrays must have "
                    "the same number of samples"
                )
            if args[kdx].ndim == 2:
                if (
                    args[kdx+1].ndim != 2
                    or args[kdx].shape[1] != args[kdx+1].shape[1]
                ):
                    raise DSPFTWPlottingException(
                        "A 2D time array must have the same "
                        "number of columns as the complex signal"
                    )

    # Work through the input argument list, separating it into chunks that go together
    t_plotargs = []
    t_args = []
    kdx = 0

    while kdx < len(args):
        if isrealobj(args[kdx]):
            t_args.append(args[kdx])
            t_args.append(args[kdx+1])

            if kdx+2 < len(args) and isinstance(args[kdx+2], str):
                t_args.append(args[kdx+2])
                kdx += 3
            else:
                t_args.append("-")
                kdx += 2

        elif iscomplexobj(args[kdx]):
            t_args.append(arange(args[kdx].shape[0]))
            t_args.append(args[kdx])

            if kdx+1 < len(args) and isinstance(args[kdx+1], str):
                t_args.append(args[kdx+1])
                kdx += 2
            else:
                t_args.append("-")
                kdx += 1

        t_plotargs.append(t_args)
        t_args = []

    # Expand all the complex arrays
    plotargs = []

    for plot_group in t_plotargs:
        if len(plot_group[1].shape) > 1:
            for kdx in range(plot_group[1].shape[1]):
                time = (
                    plot_group[0][:, kdx]
                    if plot_group[0].ndim == 2
                    else plot_group[0]
                )
                plotargs.extend([
                    time,
                    plot_group[1][:, kdx].real,
                    plot_group[1][:, kdx].imag,
                    plot_group[2]
                ])
        else:
            plotargs.extend([
                plot_group[0],
                plot_group[1].real,
                plot_group[1].imag,
                plot_group[2]
            ])

    # x = time
    # y = real part
    # z = imag part
    ax = plt.axes(projection='3d')

    for kdx in range(len(plotargs)//4):
        t_args = plotargs[kdx*4:(kdx+1)*4]
        ax.plot(*t_args, **kwargs)

    return ax.figure


def plot3c(*args, **kwargs) -> plt.Figure:
    '''
    An alias of plot_3d_complex().
    '''
    return plot_3d_complex(*args, **kwargs)
