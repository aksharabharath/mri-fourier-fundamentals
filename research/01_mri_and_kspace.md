# MRI Image Formation and K-Space

## 1. Introduction to MRI
MRI = Magnetic Resonance Imaging
- medical imaging tech that gives images of structures inside the body
- collects magnetic signals from the body and uses math to construct an image

## 2. How MRI Signals Are Generated
- hydrogen nuclei (body has large amounts of it, in water and fat)
- MRI uses property of proton called "spin"
- also has magnetic moment

### properties
- main magnetic field: MRI scanner contains a strong magnet that produces a magnetic field
- RF excitation: scanner transmits a radiofrequency pulse

## 3. Spatial Encoding
- uses magnetic field gradidents

### 3.1 Magnetic Field Gradients
- controlled change in magnetic field strength across space
- precession frequency depends on magnetic field strength
- when magnetic field changes with position, the precession frequency also changes with position

### 3.2 Slice Selection
- scanner applies a gradient along the slice direction while transmitting a frequency-selective RF pulse
- RF pulse excites nuclei within a selected range of positions

### 3.3 Frequency Encoding
- scanner needs to distinguish locations along the horizontal direction
- applies a magnetic gradient while measuring the signal
- readout gradient: applies when collecting the signal

### 3.4 Phase Encoding
- distinguish positions along the other in-plane direction
- applies gradient before the signal readout

## 4. Image Space
- representation we are accustomated to seeing
- MRI reconstruction can produce a complex-valued image
- describes information according to spatial location

## 5. K-Space
- spatial frequency domain in which MRI measurements are acquired and organizaed
- kx is horizontal and hy is vertical

### 5.1 What K-Space Represents
- conatins information about the entire spatial distrubution of the object being imaged
- Fourier component represents a spatial pattern that extends across the image
- a particular k-space coordinate describes the contribution associated with one such spatial-frequency pattern

### 5.2 How MRI Acquires K-Space
1. scanner selects a slice
2. scanner applies a phase encoding gradient
3. scanner appliess the readout gradient
4. scanner repeats the sequence

### 5.3 Cartesian Sampling
measurements are collected on a regular rectangular grid in k-space

### 5.4 Central and Outer K-Space
central k-space: low spatial frequencies
- broad image structures
- gradual intensity changes

outer k-space: high spatial frequencies:
- rapid spatial changes
- sharp transitions

## 6. Actual MRI K-Space vs. Simulated K-Space
actual - MRI scanner physically acquires signals from precessing magentization. resulting complex valued measurements are organized into -space.

simulated - calculate mathematical Fourier transform using NumPy

## Sources
Principles of MRI — Peder E. Z. Larson, Stanford
University of Illinois — MRI Signal Localization