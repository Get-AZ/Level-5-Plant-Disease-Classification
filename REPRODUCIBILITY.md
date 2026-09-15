# Reproducibility

## Runtime

- Python 3.13
- TensorFlow 2.20.0
- NumPy 2.1.3
- pandas 2.2.3
- scikit-learn 1.6.1
- Seed 42

## Inference contract

1. Decode an image as RGB.
2. Resize it to 224 × 224 using bilinear interpolation.
3. Convert it to float32.
4. Preserve the nominal 0–255 range.
5. Do not divide externally by 255.
6. Pass the tensor directly to the registered model.

The saved model performs MobileNetV2 preprocessing internally.

## Integrity

Verify public files against `MANIFEST.sha256`.

## Dataset

The raw dataset is not distributed in this repository. Users must
provide a legally obtained compatible tomato-leaf image dataset.

The published final test result must not be used for additional tuning.
