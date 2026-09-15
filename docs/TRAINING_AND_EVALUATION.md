# Training and Evaluation

## Small-batch sanity test

- Images: 30
- Images per class: 3
- Initial accuracy: 13.33%
- Final accuracy: 100.00%
- Initial loss: 2.3035
- Final loss: 0.0284

This was a memorization test, not a generalization result.

## Custom CNN baseline

- Validation accuracy: 10.20%
- Validation macro F1: 0.0185
- Predicted classes: 1/10
- Adjudication: limited

## Frozen MobileNetV2

- Validation accuracy: 77.55%
- Validation macro F1: 0.7767
- Validation loss: 0.6549
- Predicted classes: 10/10

## Fine-tuned MobileNetV2

- Validation accuracy: 69.39%
- Validation macro F1: 0.6901
- Validation loss: 0.6648
- Adjudication: rejected

## Final locked test

- Correct: 34/50
- Accuracy: 68.00%
- Macro F1: 0.6517
- Top-2 accuracy: 82.00%
- Top-3 accuracy: 86.00%

No further tuning using the final test result is authorized.
