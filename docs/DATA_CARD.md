# Data Card

## Description

The reconstruction uses a limited educational subset of tomato-leaf
images arranged in PlantVillage-style class directories.

The 318 images are not claimed to represent the complete PlantVillage
dataset.

## Composition

- Total images: 318
- Classes: 10
- Training: 219
- Validation: 49
- Test: 50
- Duplicate hashes: 0
- Cross-partition overlap: 0

## Class mapping

- `0` — `Tomato___Bacterial_spot`
- `1` — `Tomato___Early_blight`
- `2` — `Tomato___Late_blight`
- `3` — `Tomato___Leaf_Mold`
- `4` — `Tomato___Septoria_leaf_spot`
- `5` — `Tomato___Spider_mites Two-spotted_spider_mite`
- `6` — `Tomato___Target_Spot`
- `7` — `Tomato___Tomato_Yellow_Leaf_Curl_Virus`
- `8` — `Tomato___Tomato_mosaic_virus`
- `9` — `Tomato___healthy`

## Governance

Partitions were created deterministically with seed 42.
The test partition was accessed only after model selection.
It is now locked against further model development.

## Limitations

- Approximately five test images per class
- Limited image and environmental diversity
- Controlled backgrounds
- No real-field evaluation
- No geographical representativeness assessment
