from pathlib import Path

import nibabel as nib
import numpy as np

DATA_DIR = Path("data/raw/ixi_t1")


def main():
    for file_path in sorted(DATA_DIR.glob("*.nii.gz")):
        image = nib.as_closest_canonical(nib.load(file_path))
        volume = image.get_fdata()

        print(f"\n{file_path.name}")

        for index in [0, 10, 25, 50, 75, 100, 125, 140, 149]:
            image_slice = volume[:, :, index]
            percentage = np.count_nonzero(image_slice) / image_slice.size * 100

            print(f"Slice {index:3d}: {percentage:.2f}% nonzero")

if __name__ == "__main__":
    main()