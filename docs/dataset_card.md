# Dataset Card: IXI T1-Weighted Brain MRI

## 1. Dataset Overview

**Dataset:** IXI Dataset (Information eXtraction from Images)

**Source:** https://brain-development.org/ixi-dataset/

**Modality:** T1-weighted structural MRI

**Format:** NIfTI (`.nii.gz`)

**License:** Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0). Refer to the official dataset page for attribution requirements.

The IXI dataset contains structural MRI scans collected from multiple participants at different imaging sites. This project uses T1-weighted images to investigate MRI reconstruction under simulated k-space undersampling and measurement noise.

## 2. Pilot Dataset

Five subjects were selected for the initial dataset inspection and pilot experiments.

| Subject ID | Site identifier |
|---|---|
| IXI002-Guys-0828 | Guys |
| IXI012-HH-1211 | HH |
| IXI013-HH-1212 | HH |
| IXI014-HH-1236 | HH |
| IXI015-HH-1258 | HH |

These five subjects constitute a preliminary convenience sample. They are not intended to represent the full IXI population.

The eventual study targets 20 subjects, subject to further dataset inspection and selection.

## 3. Image Characteristics

Initial inspection using NiBabel produced the following observations:

| Property | Observed value |
|---|---|
| Original dimensions | 256 × 256 × 150 |
| Canonical dimensions | 150 × 256 × 256 |
| Voxel spacing | Approximately 0.9375 × 0.9375 × 1.2 mm |
| Original orientation | P, S, R |
| Canonical orientation | R, A, S |
| Stored data type | int16 |

All five scans share the same original dimensions and approximately the same voxel spacing.

After canonical reorientation, all five scans have the same array dimensions and anatomical axis convention.

## 4. Orientation Standardization

Images were loaded using NiBabel and reoriented to the closest canonical orientation:

```python
image = nib.load(file_path)
image = nib.as_closest_canonical(image)
volume = image.get_fdata()
```

The resulting orientation was verified for all five subjects as:

```text
('R', 'A', 'S')
```

This establishes a consistent anatomical axis convention.

**Limitation:** Canonical reorientation does not perform spatial registration. Corresponding voxel indices across subjects are not guaranteed to represent identical anatomical locations.

## 5. Intensity Characteristics

The scans showed substantial differences in their intensity distributions.

| Subject | Minimum | Maximum | Mean | Standard deviation |
|---|---:|---:|---:|---:|
| IXI002 | 0 | 1068.000 | 105.879 | 165.345 |
| IXI012 | 0 | 3996.749 | 393.524 | 512.655 |
| IXI013 | 0 | 4466.215 | 379.353 | 490.018 |
| IXI014 | 0 | 4479.413 | 316.366 | 511.522 |
| IXI015 | 0 | 4432.867 | 376.944 | 514.938 |

NIfTI scaling factors were also inspected through NiBabel's data proxy.

The effective scaling slopes differed across subjects, while the intercepts were zero.

These differences mean that raw intensity values should not automatically be treated as directly comparable between subjects.

The cause of the observed intensity variation has not yet been established.

## 6. Preliminary Visual Quality Control

Canonical axial slices were visually inspected at multiple positions throughout each volume.

The following observations were recorded:

- Brain anatomy becomes more prominent from the lower-index slices toward the middle of the volume.
- Cross-sectional size decreases again near the upper end.
- Internal anatomical structures are visible in the middle slices.
- Slices 50, 75, and 100 appeared reasonably complete during preliminary visual inspection.

These three slice indices are provisional candidates for the five-subject pilot.

No automated brain segmentation or anatomical registration has been performed.

## 7. Slice Selection

The initial pilot will examine three axial slices per subject:

- Slice 50
- Slice 75
- Slice 100

These positions provide samples from different portions of the volume.

This selection is preliminary and will be reviewed before the full 20-subject analysis.

The same voxel indices do not necessarily correspond to identical anatomical locations across subjects.

## 8. Dataset Limitations

The following limitations must be considered:

1. **Small pilot sample:** Five subjects are insufficient for broad population-level conclusions.
2. **Site imbalance:** Four pilot subjects are from HH and one is from Guys. Site-related differences may influence image characteristics.
3. **Intensity variability:** Differences in intensity distributions require further investigation and a consistent normalization protocol.
4. **No spatial registration:** Canonical orientation does not guarantee anatomical alignment between subjects.
5. **No brain segmentation:** Preliminary foreground checks do not distinguish brain tissue from other nonzero image content.
6. **Reconstructed source images:** The IXI images are already reconstructed MRI images. This project derives k-space computationally from those images rather than using raw scanner-acquired k-space data.

Consequently, the experiments simulate acquisition degradation and reconstruction from image-derived k-space. They do not reproduce the complete raw-data MRI acquisition pipeline.

## 9. Next Steps

Before beginning the full reconstruction experiments:

- Establish a consistent intensity normalization procedure.
- Finalize the slice-selection protocol.
- Investigate scanner/site-related variability.
- Complete quality control on the five-subject pilot.
- Expand the cohort toward the planned 20 subjects.

All preprocessing decisions and experimental parameters will be documented before the full experiment is conducted.

## 10. References

- IXI Dataset: https://brain-development.org/ixi-dataset/
- NiBabel documentation: https://nipy.org/nibabel/
