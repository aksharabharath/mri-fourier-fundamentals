# Fourier Foundations for MRI Reconstruction
A  computational imaging project exploring how 2D Fourier transforms represent digital images in the spatial-frequency domain and how the inverse transform reconstructs the original image.

## Project Overview
MRI scanners collect spatial-frequency measurements that can be used to reconstruct images. Fourier transforms provide the mathematical connection between these measurements and the spatial representation of an image.

This project explores that relationship using a synthetic image rather than raw MRI scanner data.

## Research Question
How does the 2D Discrete Fourier Transform represent an image in the spatial-frequency domain, and how accurately can the original image be recovered using the inverse transform?

## Objectives

- Understand the relationship between image space and spatial-frequency space.
- Implement centered two-dimensional Fourier and inverse Fourier transforms.
- Visualize Fourier magnitude and phase.
- Measure reconstruction accuracy.
- Verify the implementation using automated tests.

## Methods
A 128 × 128 Shepp–Logan phantom was used as the input image.

The forward transform was implemented using NumPy:

1. Apply `ifftshift()` to center the input according to the chosen convention.
2. Calculate the 2D DFT using `fft2()` with orthonormal normalization.
3. Apply `fftshift()` to center the frequency representation.

The magnitude and phase of the resulting complex-valued coefficients were visualized separately. The original complex-valued array was retained for reconstruction.

The inverse transform used `ifftshift()`, `ifft2()`, and `fftshift()` to recover the spatial image.

## Results
The reconstructed image was visually almost identical to the original image.

| Metric | Result |
|---|---:|
| Input dimensions | 128 × 128 |
| Relative reconstruction error | 4.2868 × 10⁻¹⁶ |
| Maximum absolute error | 6.6650 × 10⁻¹⁶ |
| Fourier output type | complex128 |

The very small reconstruction errors are consistent with floating-point numerical precision.

### Visualization

![Fourier analysis results](results/fourier_analysis.png)

The figure shows the original phantom, logarithmically scaled Fourier magnitude, Fourier phase, and reconstructed image.

## Automated Testing

Run the test suite with:

```bash
pytest -v
```

Four tests passed:

- Fourier output dimensions and complex data type.
- Reconstruction of a 128 × 128 array.
- Reconstruction of a 127 × 129 array.
- Reconstruction of a 64 × 96 array.

The tests use numerical tolerances to account for floating-point precision.

## Repository Structure

```text
mri-fourier-fundamentals/
├── research/
│   ├── 01_mri_and_kspace.md
│   ├── 02_spatial_frequencies.md
│   └── 03_fourier_transforms.md
├── experiments/
│   └── 01_fourier_simulator/
│       └── fourier_basics.py
├── results/
│   └── fourier_analysis.png
├── tests/
│   └── test_fourier_roundtrip.py
├── README.md
└── .gitignore
```

## Limitations
This experiment demonstrates the mathematical Fourier relationship using a synthetic image. It does not simulate physical MRI signal acquisition or use raw MRI k-space measurements.

It does not model scanner hardware, magnetic-field gradients, receiver coils, noise, or undersampling.

The experiment uses complete Fourier data and therefore does not investigate accelerated MRI reconstruction.

## Tools and Libraries

- Python
- NumPy
- Matplotlib
- scikit-image
- pytest

## Next Steps
The next project will investigate k-space undersampling, sampling masks, and the effects of missing frequency measurements on reconstructed image quality.