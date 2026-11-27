import matplotlib.pyplot as plt
from skimage.data import shepp_logan_phantom
from skimage.transform import resize
import numpy as np


# fft2c = fast Fourier transform, two-dimensional, centered
def fft2c(image):
    # Move the image center to the corner before calculating the FFT.
    image = np.fft.ifftshift(image)

    # Calculate the 2D Fourier transform.
    kspace = np.fft.fft2(image, norm="ortho")

    # Move the zero-frequency component to the center.
    kspace = np.fft.fftshift(kspace)

    return kspace


def ifft2c(kspace):
    # Undo the centering we applied during the forward transform.
    kspace = np.fft.ifftshift(kspace)

    # Convert the frequency data back into an image.
    image = np.fft.ifft2(kspace, norm="ortho")

    # Put the reconstructed image back into the centered format.
    image = np.fft.fftshift(image)

    return image


def main():
    # Start with a test image so we know what we're trying to reconstruct.
    image = shepp_logan_phantom()

    # Make it smaller so the first experiments run quickly.
    image = resize(image, (128, 128), anti_aliasing=True)

    # Convert the image into its frequency representation.
    kspace = fft2c(image)

    # Get the magnitude and phase of each frequency component.
    magnitude = np.abs(kspace)
    phase = np.angle(kspace)

    # Make weaker frequencies easier to see in the magnitude plot.
    magnitude_display = np.log1p(magnitude)

    # Reconstruct the original image from k-space.
    reconstructed = ifft2c(kspace)

    # Measure how closely the reconstruction matches the original.
    relative_error = np.linalg.norm(image - reconstructed) / np.linalg.norm(image)
    max_error = np.max(np.abs(image - reconstructed))

    print(f"Relative reconstruction error: {relative_error:.10e}")
    print(f"Maximum absolute error: {max_error:.10e}")
    print(f"K-space shape: {kspace.shape}")
    print(f"K-space data type: {kspace.dtype}")
    print(f"One k-space coefficient: {kspace[64, 64]}")
    print(f"Image shape: {image.shape}")
    print(f"Pixel range: {image.min():.3f} to {image.max():.3f}")
    print(f"Data type: {image.dtype}")

    # Compare the original image, its frequency representation, and reconstruction.
    fig, axes = plt.subplots(2, 2, figsize=(11, 10))

    axes[0, 0].imshow(image, cmap="gray")
    axes[0, 0].set_title("Original Image")

    axes[0, 1].imshow(magnitude_display, cmap="gray")
    axes[0, 1].set_title("Fourier Magnitude (Log Scale)")

    phase_plot = axes[1, 0].imshow(
        phase,
        cmap="twilight",
        vmin=-np.pi,
        vmax=np.pi
    )
    axes[1, 0].set_title("Fourier Phase")

    axes[1, 1].imshow(reconstructed.real, cmap="gray")
    axes[1, 1].set_title("Reconstructed Image")

    fig.colorbar(phase_plot, ax=axes[1, 0], label="Phase (radians)")

    for ax in axes.flat:
        ax.axis("off")

    plt.tight_layout()

    # Save the figure so I can include it in the project documentation.
    plt.savefig("results/fourier_analysis.png", dpi=300, bbox_inches="tight")

    plt.show()


if __name__ == "__main__":
    main()