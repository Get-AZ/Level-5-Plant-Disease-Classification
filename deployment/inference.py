from pathlib import Path
import json
import numpy as np
import tensorflow as tf

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "registry/level5_final_evaluated_model.keras"
CLASS_MAPPING_PATH = PROJECT_ROOT / "registry/class_mapping.json"
IMAGE_SIZE = (224, 224)

def load_artifacts():
    model = tf.keras.models.load_model(
        MODEL_PATH,
        compile=False,
    )

    with CLASS_MAPPING_PATH.open("r", encoding="utf-8") as file:
        mapping = json.load(file)

    index_to_class = {
        int(index): class_name
        for index, class_name in mapping["index_to_class"].items()
    }

    return model, index_to_class

def prepare_image(image_path):
    image_bytes = tf.io.read_file(str(image_path))

    image = tf.io.decode_image(
        image_bytes,
        channels=3,
        expand_animations=False,
    )

    image.set_shape([None, None, 3])

    image = tf.image.resize(
        image,
        IMAGE_SIZE,
        method="bilinear",
        antialias=True,
    )

    image = tf.cast(image, tf.float32)
    image = tf.expand_dims(image, axis=0)

    return image

def predict_image(image_path, model=None, index_to_class=None, top_k=3):
    if model is None or index_to_class is None:
        model, index_to_class = load_artifacts()

    image = prepare_image(image_path)
    probabilities = model.predict(image, verbose=0)[0]

    ranked_indices = np.argsort(probabilities)[::-1]
    top_indices = ranked_indices[:top_k]

    predictions = [
        {
            "rank": rank + 1,
            "class_index": int(index),
            "class_name": index_to_class[int(index)],
            "probability": float(probabilities[index]),
        }
        for rank, index in enumerate(top_indices)
    ]

    return {
        "image_path": str(image_path),
        "predicted_index": int(top_indices[0]),
        "predicted_class": index_to_class[int(top_indices[0])],
        "confidence": float(probabilities[top_indices[0]]),
        "top_predictions": predictions,
        "probability_sum": float(probabilities.sum()),
    }
