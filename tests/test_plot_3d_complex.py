import unittest
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from numpy import array

from dspftwplot.exceptions import DSPFTWPlottingException
from dspftwplot.plot_3d_complex import plot_3d_complex, plot3c


class Plot3DComplexTests(unittest.TestCase):
    """Tests for 3D complex plotting."""

    def test_invalid_argument(self):
        """Reject invalid arguments and identify their position."""
        signal = array([1+1j, -1+1j])

        with self.assertRaisesRegex(
            DSPFTWPlottingException, "Input number 1"
        ):
            plot_3d_complex(signal, None)

    def test_figure_return(self):
        """Both plotting functions return a Matplotlib Figure."""
        signal = array([1+1j, -1+1j, -1-1j, 1-1j])

        for plot_function in (plot_3d_complex, plot3c):
            with self.subTest(function=plot_function.__name__):
                fig = plot_function(signal)
                try:
                    self.assertIsInstance(fig, Figure)
                    self.assertEqual(len(fig.axes), 1)
                    self.assertEqual(fig.axes[0].name, "3d")
                finally:
                    plt.close(fig)


    def test_explicit_time_axis(self):
        """Verify 3D coordinates with a supplied time axis."""
        time = array([0, 1, 2, 3])
        signal = array([1+1j, -1+1j, -1-1j, 1-1j])

        fig = plot_3d_complex(time, signal)

        try:
            axes = fig.axes[0]
            line = axes.lines[0]

            x_data, y_data, z_data = line.get_data_3d()

            self.assertEqual(list(x_data), list(time))
            self.assertEqual(list(y_data), list(signal.real))
            self.assertEqual(list(z_data), list(signal.imag))
        finally:
            plt.close(fig)


    def test_multiple_complex_signals(self):
        """Plot two complex signals with separate formatting."""
        signal_a = array([1+1j, -1+1j, -1-1j, 1-1j])
        signal_b = array([1-1j, 1+1j, -1+1j, -1-1j])

        fig = plot_3d_complex(signal_a, 'r-', signal_b, 'b--')

        try:
            axes = fig.axes[0]
            self.assertEqual(len(axes.lines), 2)
            self.assertEqual(axes.lines[0].get_color(), 'r')
            self.assertEqual(axes.lines[1].get_color(), 'b')
        finally:
            plt.close(fig)


    def test_multicolumn_complex_array(self):
        """Plot each column of a complex array separately."""
        signal = array([
            [1+1j, 2+2j],
            [-1+1j, -2+2j],
            [-1-1j, -2-2j],
            [1-1j, 2-2j]
        ])

        fig = plot_3d_complex(signal)

        try:
            axes = fig.axes[0]
            self.assertEqual(len(axes.lines), signal.shape[1])

            for idx in range(signal.shape[1]):
                x_data, y_data, z_data = (
                    axes.lines[idx].get_data_3d()
                )

                self.assertEqual(
                    list(x_data), list(range(signal.shape[0]))
                )
                self.assertEqual(
                    list(y_data), list(signal[:, idx].real)
                )
                self.assertEqual(
                    list(z_data), list(signal[:, idx].imag)
                )
        finally:
            plt.close(fig)


    def test_empty_input(self):
        """Reject calls without a complex array."""
        with self.assertRaisesRegex(
            DSPFTWPlottingException,
            "requires at least one complex array"
        ):
            plot_3d_complex()


    def test_multicolumn_time_array(self):
        """Use the corresponding time column for each complex signal."""
        time = array([
            [0, 10],
            [1, 11],
            [2, 12],
            [3, 13]
        ])

        signal = array([
            [1+1j, 2+2j],
            [-1+1j, -2+2j],
            [-1-1j, -2-2j],
            [1-1j, 2-2j]
        ])

        fig = plot_3d_complex(time, signal)

        self.assertEqual(len(fig.axes[0].lines), 2)

        first_time, _, _ = fig.axes[0].lines[0].get_data_3d()
        second_time, _, _ = fig.axes[0].lines[1].get_data_3d()

        self.assertEqual(list(first_time), [0, 1, 2, 3])
        self.assertEqual(list(second_time), [10, 11, 12, 13])

        plt.close(fig)

    def test_invalid_array_dimensions(self):
        """Reject arrays that are not one- or two-dimensional."""
        real_3d = array([[[0, 1], [2, 3]]])
        complex_3d = array([[[1+1j, 2+2j]]])

        for signal in (real_3d, complex_3d):
            with self.subTest(shape=signal.shape):
                with self.assertRaisesRegex(
                    DSPFTWPlottingException,
                    "must be a 1D or 2D array"
                ):
                    plot_3d_complex(signal)


    def test_mismatched_sample_counts(self):
        """Reject time and signal arrays with different lengths."""
        time = array([0, 1, 2])
        signal = array([1+1j, -1+1j, -1-1j, 1-1j])

        with self.assertRaisesRegex(
            DSPFTWPlottingException,
            "same number of samples"
        ):
            plot_3d_complex(time, signal)


    def test_mismatched_column_counts(self):
        """Reject 2D time and signal arrays with different column counts."""
        time = array([
            [0, 10, 20],
            [1, 11, 21],
            [2, 12, 22]
        ])

        signal = array([
            [1+1j, 2+2j],
            [-1+1j, -2+2j],
            [-1-1j, -2-2j]
        ])

        with self.assertRaisesRegex(
            DSPFTWPlottingException,
            "same number of columns"
        ):
            plot_3d_complex(time, signal)

if __name__ == "__main__":
    unittest.main()
