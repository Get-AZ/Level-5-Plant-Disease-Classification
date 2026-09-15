# Model Card

## Identity

- Name: Level 5 Final Evaluated Plant Disease Model
- Architecture: MobileNetV2 with a custom classification head
- Base weights: ImageNet
- Base training state: frozen
- Classes: 10
- Input: 224 × 224 RGB
- SHA256: `782c887ce03ab33930e5fe8046586a482e7dc83f7d668ca3af98db3a2f9dcb3f`

## Intended use

- Computer-vision education
- Portfolio demonstration
- Controlled experimentation
- Transfer-learning methodology
- Reproducibility and governance demonstration

## Out-of-scope use

- Production agricultural diagnosis
- Replacement for agricultural experts
- Treatment recommendation
- Safety-critical decisions
- Claims of validated real-field performance

## Preprocessing

The model receives raw RGB float32 values in the nominal 0–255 range.
It performs MobileNetV2 preprocessing internally using
`Rescaling(scale=1/127.5, offset=-1)`.

External normalization must not be applied.

## Selection

The model was selected using validation cross-entropy before the test
partition was accessed.

- Validation accuracy: 0.7755
- Validation macro F1: 0.7767
- Validation loss: 0.6549

## Final test

- Test images: 50
- Accuracy: 0.6800
- Macro precision: 0.7127
- Macro recall: 0.6800
- Macro F1: 0.6517
- Weighted F1: 0.6517
- Top-2 accuracy: 0.8200
- Top-3 accuracy: 0.8600
- Accuracy interval: 0.5419–0.7924

The test sample is small and does not establish field performance.
