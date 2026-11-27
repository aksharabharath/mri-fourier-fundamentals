# Experiment 01: 2D Fourier Transform and Image Reconstruction

## Objective

Implement a centered 2D Fourier transform and its inverse, then evaluate how accurately the original synthetic image can be reconstructed.

## Input Data

The experiment uses the Shepp–Logan phantom from `scikit-image`.

The image is resized to 128 × 128 pixels before processing.

## Implementation

The script contains two main functions:

### `fft2c(image)`

Converts the centered spatial image into centered frequency-domain data.

The function:
1. Applies `np.fft.ifftshift()`.
2. Calculates the 2D Fourier transform with `np.fft.fft2()`.
3. Applies `np.fft.fftshift()`.

### `ifft2c(kspace)`

Converts centered frequency-domain data back into an image.

The function:
1. Reverses the frequency centering with `np.fft.ifftshift()`.
2. Calculates the inverse transform with `np.fft.ifft2()`.
3. Restores the centered image arrangement with `np.fft.fftshift()`.

Both functions use `norm="ortho"`.

## Frequency Analysis

The script calculates and displays:

- Fourier magnitude using `np.abs()`.
- Fourier phase using `np.angle()`.
- Log-scaled magnitude using `np.log1p()`.

The original complex-valued Fourier coefficients are preserved for reconstruction.

## Reconstruction Evaluation

Two error measurements are calculated.

**Relative L2 reconstruction error**

\[
E =
\frac{\|I-I_{\mathrm{reconstructed}}\|_2}
{\|I\|_2}
\]

**Maximum absolute pixel error**

\[
E_{\max} =
\max_{x,y}|I(x,y)-I_{\mathrm{reconstructed}}(x,y)|
\]

## Results

| Measurement | Result |
|---|---:|
| Image dimensions | 128 × 128 |
| Relative L2 error | 4.2868 × 10⁻¹⁶ |
| Maximum absolute error | 6.6650 × 10⁻¹⁶ |

The reconstructed image closely matches the original, with differences at the level of floating-point numerical precision.

## Running the Experiment

From the repository root:

```bash
python experiments/01_fourier_simulator/fourier_basics.py
```

The resulting four-panel visualization is saved to:

```text
results/fourier_analysis.png
```

## Running the Tests

```bash
pytest -v
```

The tests verify output shape, complex-valued Fourier coefficients, and reconstruction accuracy across even- and odd-sized arrays.

## Limitations

This is a synthetic Fourier reconstruction experiment. It demonstrates the mathematical relationship between spatial and frequency representations but does not reproduce the complete physical MRI acquisition process.