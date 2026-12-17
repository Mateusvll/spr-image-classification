import unittest
import numpy as np
from scripts.extract_mean_feature_maps import mean_map


class MeanMapTests(unittest.TestCase):
    def test_spatial_dimensions_and_channel_mean(self):
        activation = np.array([[[1., 3.], [2., 6.]],
                               [[4., 8.], [1., 9.]]])
        expected = np.array([[2., 4.], [6., 5.]])
        np.testing.assert_array_equal(mean_map(activation), expected)

    def test_single_image_batch(self):
        activation = np.arange(24.).reshape(1, 2, 3, 4)
        np.testing.assert_array_equal(mean_map(activation), activation[0].mean(-1))

    def test_rejects_unexpected_shape(self):
        for invalid in (np.ones((2, 2)), np.ones((2, 3, 4, 5))):
            with self.assertRaises(ValueError):
                mean_map(invalid)

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            mean_map(np.array([[[np.nan]]]))


if __name__ == "__main__":
    unittest.main()
