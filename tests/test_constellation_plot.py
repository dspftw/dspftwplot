
import unittest
from unittest.mock import patch

import numpy as np

from dspftwplot.constellation_plot import constellation_plot


class ConstellationPlotTests(unittest.TestCase):

    def test_decimal_labels_and_normalization(self):
        constellation = np.array([1+1j, -1+1j, -1-1j, 1-1j])

        with patch("matplotlib.pyplot.scatter") as scatter, \
             patch("matplotlib.pyplot.show"):
            result = constellation_plot(constellation)

        self.assertEqual(scatter.call_count, 4)

        labels = [call.kwargs["marker"] for call in scatter.call_args_list]
        self.assertEqual(labels, ["$0$", "$1$", "$2$", "$3$"])

        np.testing.assert_allclose(
            np.mean(np.abs(result)**2), 1.0
        )

    def test_binary_labels(self):
        constellation = np.exp(
            1j * 2 * np.pi * np.arange(8) / 8
        )

        with patch("matplotlib.pyplot.scatter") as scatter, \
             patch("matplotlib.pyplot.show"):
            constellation_plot(constellation, binary_mode=1)

        labels = [call.kwargs["marker"] for call in scatter.call_args_list]

        self.assertEqual(
            labels,
            ["$000$", "$001$", "$010$", "$011$",
             "$100$", "$101$", "$110$", "$111$"]
        )

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            constellation_plot(np.array([]))

        with self.assertRaises(ValueError):
            constellation_plot(np.array([1+1j]), binary_mode=2)

        with self.assertRaises(ValueError):
            constellation_plot(np.array([1+1j]), scale=-1)


    def test_zero_power_constellation(self):
        constellation = np.array([0j, 0j, 0j, 0j])

        with patch("matplotlib.pyplot.show"):
            with self.assertRaisesRegex(ValueError, "zero power"):
                constellation_plot(constellation)

    def test_nonfinite_constellation(self):
        for bad_value in [np.nan, np.inf, -np.inf]:
            with self.subTest(bad_value=bad_value):
                constellation = np.array([1+1j, bad_value+0j])

                with patch("matplotlib.pyplot.show"):
                    with self.assertRaises(ValueError):
                        constellation_plot(constellation)

if __name__ == "__main__":
    unittest.main()
