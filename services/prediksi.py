import numpy as np
import flet as ft
from pathlib import Path
from database.database import fetch_one

import onnxruntime as ort
import numpy as np
from PIL import Image

# class Prediksi:
#     def __init__(self):
#         self.path = Path(__file__).parent.parent

#     def prediksi(self, jenis_tanaman: str | None = None):
#         print("prediksi dimulai")
#         # 1. Load model TFLite & alokasikan tensor
#         interpreter = litert.Interpreter(model_path=f"{self.path}/models/mobilenetv2_tanaman.tflite")
#         interpreter.allocate_tensors()

#         # Dapatkan detail input dan output tensor
#         input_details = interpreter.get_input_details()
#         output_details = interpreter.get_output_details()

#         # Load class names
#         with open(f"{self.path}/models/class_names.txt", "r") as f:
#             class_names = [line.strip() for line in f.readlines()]

#         # 2. Prepare gambar
#         img = tf.keras.utils.load_img(f"{self.path}/assets/data/img_pred.png", target_size=(224, 224))
#         img_array = tf.keras.utils.img_to_array(img)
#         img_array = np.expand_dims(img_array, axis=0).astype(np.float32)

#         # 3. Jalankan inferensi pada TFLite
#         interpreter.set_tensor(input_details[0]['index'], img_array)
#         interpreter.invoke()

#         label = ""

#         # 4. Ambil hasil prediksi
#         output_data = interpreter.get_tensor(output_details[0]['index'])
#         if jenis_tanaman == "None":
#             predicted_class_idx = np.argmax(output_data[0])
#             confidence = output_data[0][predicted_class_idx] * 100
#             label = " ".join(class_names[predicted_class_idx].split("_"))

#             print(f"Hasil Prediksi : {label}")
#             print(f"Keyakinan      : {confidence:.2f}%")
#         else:
#             candidate = []
#             predicted_class_idx = output_data[0]
#             for i, x in enumerate(predicted_class_idx):
#                 if jenis_tanaman in class_names[i].lower():
#                     candidate.append(output_data[0][i])
#                 else:
#                     candidate.append(0)
#             predict_idx = np.argmax(candidate)
#             label = " ".join(class_names[predict_idx].split("_"))
#             print(f"Hasil Prediksi : {label}")
#             print(f"Keyakinan      : {output_data[0][predict_idx] * 100:.2f}%")
#         ft.context.page.navigate(f"/diagnosis/{label}")


class Prediksi:
    def __init__(self):
        self.path = Path(__file__).parent.parent
        self.MODEL_PATH = f"{self.path}/models/mobilenetv2.onnx"
        self.CLASS_NAMES_PATH = f"{self.path}/models/class_names.txt"

        # ============================================================
        # LOAD CLASS NAMES
        # ============================================================

        with open(self.CLASS_NAMES_PATH, "r", encoding="utf-8") as f:
            self.class_names = [
                line.strip()
                for line in f
                if line.strip()
            ]


        # ============================================================
        # LOAD ONNX MODEL
        # ============================================================

        self.session = ort.InferenceSession(
            self.MODEL_PATH,
            providers=["CPUExecutionProvider"]
        )

        self.input_info = self.session.get_inputs()[0]
        self.output_info = self.session.get_outputs()[0]

        self.input_name = self.input_info.name
        self.output_name = self.output_info.name

    def prepare_image(self, image_path):
        image = Image.open(
            image_path
        ).convert("RGB")

        # Ambil ukuran input model
        shape = self.input_info.shape
        height = int(shape[1])
        width = int(shape[2])
        image = image.resize(
            (width, height)
        )
        image = np.asarray(
            image,
            dtype=np.float32
        )
        image = np.expand_dims(
            image,
            axis=0
        )

        return image

    def predict(self, image_path, jenis_tanaman):
        input_data = self.prepare_image(
            image_path
        )
        result = self.session.run(
            [self.output_name],
            {
                self.input_name: input_data
            }
        )
        output = result[0]
        probabilities = output[0]

        if jenis_tanaman == "None":
            class_index = int(np.argmax(probabilities))
            confidence = float(probabilities[class_index])
            if class_index >= len(self.class_names):
                raise ValueError(
                    f"Class index {class_index} "
                    f"tidak tersedia. "
                    f"Jumlah class: {len(self.class_names)}"
                )

            class_name = self.class_names[class_index]
        else:
            candidate = []
            for i, x in enumerate(probabilities):
                if jenis_tanaman in self.class_names[i].lower():
                    candidate.append(probabilities[i])
                else:
                    candidate.append(0)

            class_index = np.argmax(candidate)
            class_name = self.class_names[class_index]
            confidence = float(
                probabilities[class_index]
            )

        return (
            class_index,
            class_name,
            confidence
        )

    def run(self, jenis_tanaman):
        self.class_index, self.class_name, self.confidence = self.predict(
            f"{self.path}/assets/data/img_pred.png",
            jenis_tanaman
        )
        label = " ".join(self.class_name.split("_"))

        print("\n==============================")
        print("HASIL PREDIKSI")
        print("==============================")
        print("Class index :", self.class_index)
        print("Class name  :", label)
        print(
            f"Confidence  : {self.confidence * 100:.2f}%"
        )
        print("==============================")

        ft.context.page.navigate(f"/diagnosis/{label}")