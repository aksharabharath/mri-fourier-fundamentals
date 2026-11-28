from pathlib import Path

import nibabel as nib
import matplotlib.pyplot as plt

DATA_DIR = Path("data/raw/ixi_t1")
OUTPUT_DIR = Path("results/figures")

SLICE_INDICES = [0, 25, 50, 75, 100, 125, 149]


def main():
    scan_files = sorted(DATA_DIR.glob("*.nii.gz"))

    fig, axes = plt.subplots(
        len(scan_files),
        len(SLICE_INDICES),
        figsize=(16, 12)
    )

    for row, file_path in enumerate(scan_files):
        image = nib.as_closest_canonical(nib.load(file_path))
        volume = image.get_fdata()

        for col, index in enumerate(SLICE_INDICES):
            image_slice = volume[:, :, index]

            axes[row, col].imshow(
                image_slice.T,
                cmap="gray",
                origin="lower"
            )

            axes[row, col].set_title(f"Slice {index}")
            axes[row, col].axis("off")

        axes[row, 0].set_ylabel(
            file_path.name,
            fontsize=8
        )

    fig.suptitle("IXI T1 MRI: Axial Slice Quality Control")
    plt.tight_layout()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(
        OUTPUT_DIR / "ixi_axial_slice_qc.png",
        dpi=200
    )
    plt.show()


if __name__ == "__main__":
    main()