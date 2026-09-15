from pathlib import Path
from PIL import Image
import numpy as np
import streamlit as st
import tensorflow as tf
import json

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "registry/level5_final_evaluated_model.keras"
CLASS_MAPPING_PATH = PROJECT_ROOT / "registry/class_mapping.json"
MAX_UPLOAD_BYTES = 10 * 1024 * 1024

st.set_page_config(
    page_title="Tomato Leaf Classification",
    page_icon="🌿",
    layout="centered",
)

@st.cache_resource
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

def prepare_uploaded_image(uploaded_file):
    image = Image.open(uploaded_file).convert("RGB")

    image_array = np.asarray(image)

    image_tensor = tf.convert_to_tensor(
        image_array,
        dtype=tf.float32,
    )

    image_tensor = tf.image.resize(
        image_tensor,
        [224, 224],
        method="bilinear",
        antialias=True,
    )

    image_tensor = tf.expand_dims(
        image_tensor,
        axis=0,
    )

    return image, image_tensor

def readable_class_name(class_name):
    return class_name.replace("Tomato___", "").replace("_", " ")

st.title("🌿 Tomato Leaf Classification")

st.write(
    "Upload a tomato-leaf image to obtain the model’s top three "
    "class predictions."
)

st.info(
    "Educational proof of concept. This application is not a "
    "production diagnostic system and provides no treatment advice."
)

with st.expander("Model evidence and limitations"):
    st.markdown(
        "- Model: frozen MobileNetV2 ImageNet feature extractor\n"
        "- Final locked test accuracy: 68.00% on 50 images\n"
        "- Final macro F1: 0.6517\n"
        "- Top-3 accuracy: 86.00%\n"
        "- Real-field performance was not evaluated\n"
        "- Early Blight and Late Blight had limited test recall"
    )

uploaded_file = st.file_uploader(
    "Choose a JPG, JPEG, or PNG image",
    type=["jpg", "jpeg", "png"],
)

if uploaded_file is not None:
    if uploaded_file.size > MAX_UPLOAD_BYTES:
        st.error("The uploaded file exceeds the 10 MB limit.")
        st.stop()

    try:
        model, index_to_class = load_artifacts()

        display_image, image_tensor = prepare_uploaded_image(
            uploaded_file
        )

        st.image(
            display_image,
            caption="Uploaded tomato-leaf image",
            use_container_width=True,
        )

        probabilities = model.predict(
            image_tensor,
            verbose=0,
        )[0]

        ranked_indices = np.argsort(probabilities)[::-1]
        top_indices = ranked_indices[:3]

        predicted_index = int(top_indices[0])
        predicted_class = index_to_class[predicted_index]
        confidence = float(probabilities[predicted_index])

        st.subheader("Model result")

        st.metric(
            label="Top predicted class",
            value=readable_class_name(predicted_class),
        )

        st.metric(
            label="Model confidence",
            value=f"{confidence:.2%}",
        )

        if confidence < 0.60:
            st.warning(
                "Low-confidence output. The image should not be "
                "used for any agricultural decision."
            )

        st.subheader("Top three predictions")

        for rank, index in enumerate(top_indices, start=1):
            class_name = readable_class_name(
                index_to_class[int(index)]
            )

            probability = float(probabilities[index])

            st.write(
                f"{rank}. {class_name}: {probability:.2%}"
            )

            st.progress(
                min(max(probability, 0.0), 1.0)
            )

        st.caption(
            "A confidence score is a model probability, not a "
            "confirmed biological diagnosis."
        )

    except Exception as error:
        st.error(
            f"Unable to process the image: {type(error).__name__}: {error}"
        )

st.divider()

st.caption(
    "Level 5 Plant Disease Classification Reconstruction | "
    "Educational use only"
)
