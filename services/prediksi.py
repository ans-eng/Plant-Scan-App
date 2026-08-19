import numpy as np
import flet as ft
import tensorflow as tf
import ai_edge_litert.interpreter as litert
from pathlib import Path
from database.database import fetch_one

class Prediksi:
    def __init__(self):
        self.path = Path(__file__).parent.parent

    def prediksi(self):
        print("prediksi dimulai")
        # 1. Load model TFLite & alokasikan tensor
        interpreter = litert.Interpreter(model_path=f"{self.path}/models/mobilenetv2_tanaman.tflite")
        interpreter.allocate_tensors()

        # Dapatkan detail input dan output tensor
        input_details = interpreter.get_input_details()
        output_details = interpreter.get_output_details()

        # Load class names
        with open(f"{self.path}/models/class_names.txt", "r") as f:
            class_names = [line.strip() for line in f.readlines()]

        # 2. Prepare gambar
        img = tf.keras.utils.load_img(f"{self.path}/assets/data/img_pred.png", target_size=(224, 224))
        img_array = tf.keras.utils.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0).astype(np.float32)

        # 3. Jalankan inferensi pada TFLite
        interpreter.set_tensor(input_details[0]['index'], img_array)
        interpreter.invoke()

        # 4. Ambil hasil prediksi
        output_data = interpreter.get_tensor(output_details[0]['index'])
        predicted_class_idx = np.argmax(output_data[0])
        confidence = output_data[0][predicted_class_idx] * 100
        label = " ".join(class_names[predicted_class_idx].split("_"))

        print(f"Hasil Prediksi : {label}")
        print(f"Keyakinan      : {confidence:.2f}%")

        ft.context.page.navigate(f"/diagnosis/{label}")