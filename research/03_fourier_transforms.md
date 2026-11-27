
## 1. Introduction to Fourier Transforms
- mathematical operation that changes how a signal is represented. Instead of describing a signal only by its values at different positions, it describes the signal in terms of the frequencies that contribute to it.

For an image, this means changing from the **spatial domain** to the **spatial-frequency domain**.

- In the spatial domain, an image is described by pixel values and their locations.
- In the frequency domain, an image is described by coefficients that indicate the strength and phase of different spatial-frequency patterns.

A useful way to think about the Fourier transform is as a way to decompose a complicated signal into simpler sinusoidal components. The inverse Fourier transform combines those components to recover the signal.

The Fourier transform does not discard the image's information when all coefficients are retained. It represents the same information in a different form.

### 1.1 Why use a Fourier transform for images?

Images contain patterns that change at different spatial frequencies. A Fourier representation makes those frequency components explicit. This is useful in image processing because operations such as filtering, blurring, and analyzing repeating patterns can be understood in the frequency domain.

It is also fundamental to conventional Cartesian MRI reconstruction: the measured MRI data are organized in k-space, and a Fourier-based reconstruction converts fully sampled k-space measurements into an image.

---

## 2. Sinusoidal Waves

### 2.1 Sine and cosine functions

A sinusoidal wave is a smooth, repeating mathematical pattern. 

The amplitude controls the size of the wave's variation. The frequency controls how often it repeats over distance. The phase controls the position of the wave within its cycle.

### 2.2 Signal decomposition

A complicated signal can be represented as a combination of sinusoidal components with different frequencies, amplitudes, and phases. The Fourier transform calculates the coefficients associated with those components.

For an image, the same idea applies in two spatial dimensions. Different combinations of horizontal and vertical spatial frequencies contribute to the image's overall pattern.

A real image is not usually just one sinusoid. It contains many frequency components at once.

### 2.3 Complex exponentials

Sine and cosine can be represented together using complex exponentials. This is useful because Fourier transforms use complex exponential functions as their building blocks.


This expression represents a sinusoidal pattern at spatial frequency. The real and imaginary parts work together to represent the wave's phase.

---

## 3. Complex Numbers in Fourier Analysis

### 3.1 Real and imaginary components

A complex number has a real part and an imaginary part. 

Fourier transforms generally produce complex-valued coefficients, even when the original image contains only real pixel values. The complex form lets each coefficient represent both the strength and phase of a frequency component.

### 3.2 Euler's formula and polar form

A complex number can also be represented using magnitude and phase

In a Fourier transform:

- **Magnitude** describes the strength of a frequency component.
- **Phase** describes its phase position. Phase affects how the frequency components line up when the image is reconstructed.

Both are needed to preserve the complete Fourier representation. Keeping only the magnitude generally does not allow the original image to be reconstructed accurately.

---

## 4. Discrete Fourier Transform (DFT)

### 4.1 Why the DFT is needed

A digital image is a finite grid of sampled pixel values. It is not a continuous function with infinitely many positions. The **Discrete Fourier Transform (DFT)** is the Fourier transform defined for a finite set of samples.

The DFT maps a finite sequence of values to a finite set of frequency coefficients. For a two-dimensional image, the two-dimensional DFT is used.

### 4.2 One-dimensional DFT


The DFT calculates one coefficient for each discrete frequency index. Each coefficient describes how strongly the corresponding complex sinusoidal pattern contributes to the input sequence.

The coefficients are generally complex-valued; in this particular example they happen to be real.

### 4.3 Two-dimensional DFT

An image varies along two spatial dimensions, so its DFT has two frequency indices. For an image with \(M\) rows and \(N\) columns, one common definition is:


The two sums account for the image's two dimensions. The output has the same number of frequency coefficients as the input has pixels: an \(M\times N\) image produces an \(M\times N\) array of complex coefficients.

A coefficient \(F[u,v]\) is not the value of one original pixel. It describes the contribution of a spatial-frequency pattern across the image.

### 4.4 DFT conventions

The exact signs and normalization factors used in DFT formulas can vary between references and software libraries. The forward and inverse definitions must be paired consistently. NumPy's default convention leaves the forward transform unscaled and applies the normalization in the inverse transform. NumPy also supports an orthonormal convention using `norm="ortho"`.

---

## 5. Magnitude and Phase

### 5.1 Magnitude
The magnitude of a Fourier coefficient indicates the strength of that frequency component. A magnitude spectrum displays the magnitudes of the Fourier coefficients.

In NumPy, magnitude can be calculated with:


### 5.2 Phase

The phase of a complex coefficient describes its angle in the complex plane.


Phase affects how the sinusoidal components align when they are combined. It therefore carries important information about the structure and position of patterns in the reconstructed image.

### 5.3 Why both matter

The Fourier representation contains both magnitude and phase. Reconstructing an image requires the complex coefficients, including their magnitude and phase information. Keeping only the magnitude generally loses information needed to recover the original image.

For this experiment, magnitude and phase will be visualized separately, but the inverse transform will use the original complex-valued Fourier array.

---

## 6. Inverse Fourier Transform

### 6.1 Reconstruction

The inverse Discrete Fourier Transform (IDFT) converts frequency coefficients back into the original sampled signal. In two dimensions, the inverse transform reconstructs the image from its 2D Fourier coefficients.

The inverse has a positive sign in the exponential and a normalization factor of \(1/(MN)\) under this convention.

### 6.2 Forward and inverse relationship

The forward transform changes the representation from image space to frequency space. The inverse transform changes it back.

If all coefficients are retained and the transforms use matching conventions, the inverse transform recovers the original image. In a computer, the reconstructed values may differ by tiny amounts because of finite floating-point precision.

---

## 7. DFT versus FFT

The **DFT** is the mathematical transformation. The **Fast Fourier Transform (FFT)** is a family of efficient algorithms for calculating the DFT.

They are not two different frequency representations. An FFT algorithm computes the same DFT result much more efficiently than a straightforward direct calculation for large inputs.

For a one-dimensional input of length \(N\):

- A direct DFT calculation has a computational cost that grows approximately as \(O(N^2)\).
- A typical FFT algorithm has a computational cost that grows approximately as \(O(N\log N)\).

This efficiency makes FFT algorithms practical for large images and multidimensional data.

NumPy's `np.fft.fft2()` computes the two-dimensional DFT using an FFT algorithm.

---

## 8. Frequency Ordering and Centering

### 8.1 FFT output ordering

By default, NumPy stores the zero-frequency coefficient in the low-order corner of the transformed array. Positive and negative frequencies follow in the standard FFT ordering.

This ordering is suitable for computation, but it is less intuitive for displaying a frequency spectrum.

### 8.2 `fftshift()` and `ifftshift()`

`np.fft.fftshift()` rearranges the Fourier array so that the zero-frequency component is at the center. This is useful for visualization because low frequencies then appear around the center and higher frequencies appear farther away.

These functions rearrange array elements; they do not calculate another Fourier transform. For a centered transform implementation, the input and output shifts must be paired consistently. The difference between `fftshift` and `ifftshift` matters for odd-sized arrays, so they should not be treated as interchangeable in every case.

---

## 9. Fourier Spectrum Visualization

### 9.1 Magnitude spectrum

The magnitude spectrum displays the magnitude of each Fourier coefficient.

It shows the strength of the different spatial-frequency components.

### 9.2 Logarithmic scaling

Fourier magnitudes can vary over a large numerical range. A few large values can make smaller values difficult to see in a normal grayscale display.



This is only a display transformation. The original complex Fourier coefficients must be kept unchanged for reconstruction.

### 9.3 Phase spectrum

The phase spectrum displays the phase of each Fourier coefficient.

Magnitude and phase show different aspects of the Fourier representation. The magnitude shows frequency strength, while phase describes the phase alignment of those components.

---

## 10. Numerical Reconstruction Accuracy

### 10.1 Floating-point precision

Computers store numerical values with finite precision. As a result, mathematical operations can introduce very small rounding differences. This means a reconstructed image may not be bit-for-bit identical to the original, even when the transform is implemented correctly.

### 10.2 Relative reconstruction error

A useful way to measure reconstruction accuracy is relative L2 error.

A smaller relative error means the reconstructed image is closer to the original relative to the original image's magnitude.

Another useful check is the maximum absolute pixel error.

For a full Fourier transform followed by its correctly paired inverse, both errors should be very close to zero, subject to numerical precision.

### 10.3 Normalization

Fourier transform implementations use different normalization conventions. With NumPy's default convention, the forward transform is unscaled and the inverse transform applies the normalization. With `norm="ortho"`, the forward and inverse transforms use symmetric normalization factors.

For this project, using `norm="ortho"` in both `fft2()` and `ifft2()` gives a consistent orthonormal transform pair. The important point is to use the same convention for the forward and inverse operations.

---

## 11. Connection to MRI Reconstruction

In conventional Cartesian MRI, gradient waveforms determine the spatial-frequency locations sampled during acquisition. The resulting complex measurements are organized in k-space.

For a fully sampled Cartesian acquisition under the appropriate reconstruction model, an inverse Fourier transform converts the k-space data into an image.

In this project, the process is simplified:

1. Start with a synthetic digital image.
2. Calculate its Fourier transform using NumPy.
3. Treat the resulting complex frequency array as a simulated k-space representation.
4. Apply the inverse Fourier transform.
5. Compare the reconstructed image with the original.

This experiment demonstrates the mathematical relationship behind Fourier-based MRI reconstruction. It does **not** simulate the full MRI scanner or acquire real MRI measurements. It does not model RF excitation, gradient timing, receiver coils, noise, or other acquisition effects.

---

## Sources
MIT — Foundations of Computer Vision, Chapter 16: Fourier Analysis
UC Berkeley — Programming for Mathematical Applications: The Fourier Transform
NumPy — Official FFT documentation