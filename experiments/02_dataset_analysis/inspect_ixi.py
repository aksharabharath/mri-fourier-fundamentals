
from pathlib import Path

import nibabel as nib
import numpy as np

DATA_DIR = Path("data/raw/ixi_t1")


def inspect_scan(file_path):
    image = nib.load(file_path)
    volume = image.get_fdata()

    header = image.header
    print(f"Data proxy slope: {image.dataobj.slope}")
    print(f"Data proxy intercept: {image.dataobj.inter}")

    print(f"Affine matrix:\n{image.affine}")
    print(f"Scaling slope: {header['scl_slope']}")
    print(f"Scaling intercept: {header['scl_inter']}")
    print(f"Qform code: {header['qform_code']}")
    print(f"Sform code: {header['sform_code']}")

    print(f"\nSubject: {file_path.name}")
    print(f"Dimensions: {volume.shape}")
    print(f"Voxel spacing (mm): {header.get_zooms()[:3]}")
    print(f"Orientation: {nib.aff2axcodes(image.affine)}")
    print(f"Data type: {image.get_data_dtype()}")
    print(f"Intensity minimum: {np.min(volume):.3f}")
    print(f"Intensity maximum: {np.max(volume):.3f}")
    print(f"Intensity mean: {np.mean(volume):.3f}")
    print(f"Intensity standard deviation: {np.std(volume):.3f}")
    print(f"Nonzero voxel percentage: {np.count_nonzero(volume) / volume.size * 100:.2f}%")


def main():
    scan_files = sorted(DATA_DIR.glob("*.nii.gz"))

    if not scan_files:
        raise FileNotFoundError(f"No MRI scans found in {DATA_DIR}")

    print(f"Found {len(scan_files)} MRI scans.")

    for file_path in scan_files:
        inspect_scan(file_path)


if __name__ == "__main__":
    main()