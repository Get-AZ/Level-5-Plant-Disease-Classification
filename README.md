![Level 5 Plant Disease Classification](./Level%205.png?raw=true)

# Level 5 — Plant Disease Classification

A reproducible educational computer-vision project for classifying
tomato-leaf images into ten classes using MobileNetV2 transfer learning.

## System Architecture

```mermaid
flowchart TD
  N1["Tomato leaf images"]
  N2["Deterministic partitions"]
  N3["Training and validation"]
  N4["Compare CNN and MobileNetV2 candidates"]
  N5["Frozen MobileNetV2"]
  N6["Locked test"]
  N7["Final evaluation"]
  N8["Streamlit image upload"]
  N9["RGB resize to 224 by 224"]
  N10["Saved classifier"]
  N11["Ten-class scores"]
  N1 --> N2
  N2 --> N3
  N3 --> N4
  N4 --> N5
  N2 --> N6
  N6 --> N7
  N5 --> N7
  N8 --> N9
  N9 --> N10
  N10 --> N11
  N5 --> N10
```

The saved model handles MobileNetV2 input scaling internally. The test partition is used for the final locked evaluation.

## Project outcome

The reconstruction corrected a preprocessing defect in the original
pipeline, established deterministic data partitions, compared a Custom
CNN with frozen and fine-tuned MobileNetV2 candidates, and completed one
locked final test evaluation.

## Final evaluated model

- Architecture: MobileNetV2
- Pretrained weights: ImageNet
- Feature extractor: frozen
- Output classes: 10
- Model input: 224 × 224 × 3 RGB
- Input range: raw float32 0–255
- Internal preprocessing: MobileNetV2 -1 to 1 scaling
- SHA256: `782c887ce03ab33930e5fe8046586a482e7dc83f7d668ca3af98db3a2f9dcb3f`

## Dataset governance

- Total images: 318
- Training images: 219
- Validation images: 49
- Test images: 50
- Duplicate-content groups: 0
- Cross-partition overlap: 0

The raw dataset and private path-based manifests are intentionally not
included in this repository.

## Final locked test result

- Accuracy: 68.00% (34/50)
- Macro F1: 0.6517
- Weighted F1: 0.6517
- Top-2 accuracy: 82.00%
- Top-3 accuracy: 86.00%
- Cross-entropy: 1.0801
- Accuracy 95% Wilson interval: 54.19%–79.24%

## Run the Streamlit application

```bash
pip install -r requirements.txt
streamlit run deployment/streamlit_app.py
```

## Repository structure

```text
deployment/     Streamlit application and inference module
docs/           Model, data, architecture, and evaluation documentation
registry/       Evaluated model and inference contracts
results/        Final aggregate and per-class evaluation results
assets/         Validation-only Grad-CAM evidence
```

## Responsible-use boundary

This repository is an educational proof of concept. The model is not a
production agricultural diagnostic system, was not validated on real
farm imagery, and provides no treatment recommendation.
