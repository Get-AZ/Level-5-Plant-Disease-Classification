# Model Architecture

## Registered architecture

1. Raw RGB input: 224 × 224 × 3
2. Training-only augmentation
3. MobileNetV2 preprocessing to approximately -1 through 1
4. Frozen MobileNetV2 ImageNet feature extractor
5. Global average pooling
6. Classifier BatchNormalization
7. Dense layer with 256 ReLU units
8. Dropout at 0.35
9. Ten-unit softmax output

## Parameters

- Total parameters: 2,593,610
- Trainable classifier parameters: 333,066
- Frozen MobileNetV2 parameters: 2,257,984

## Selection rationale

The Custom CNN produced 10.20% validation accuracy and predicted one
class. Frozen MobileNetV2 achieved 77.55% validation accuracy and
0.7767 macro F1.

Fine-tuning increased validation loss from 0.6549 to 0.6648.
The frozen checkpoint was therefore retained.
