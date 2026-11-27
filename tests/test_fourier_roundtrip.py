
from pathlib import Path
import sys

import numpy as np
import pytest


# Let the tests import the functions from our experiment folder.
experiment_folder = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "01_fourier_simulator"
)
sys.path.insert(0, str(experiment_folder))

from fourier_basics import fft2c, ifft2c


def test_fft_output_shape_and_type():
    # Make a small image to test the forward transform.
    image = np.ones((8, 10))

    kspace = fft2c(image)

    # The frequency array should have the same dimensions.
    assert kspace.shape == image.shape

    # Fourier coefficients should be complex-valued.
    assert np.iscomplexobj(kspace)


@pytest.mark.parametrize("shape", [(128, 128), (127, 129), (64, 96)])
def test_fourier_roundtrip(shape):
    # Use random values to check more than just one particular image.
    rng = np.random.default_rng(42)
    image = rng.random(shape)

    kspace = fft2c(image)
    reconstructed = ifft2c(kspace)

    # The reconstructed image should match the original within numerical precision.
    np.testing.assert_allclose(
        reconstructed,
        image,
        rtol=1e-12,
        atol=1e-12
    )
