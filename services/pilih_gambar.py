import flet as ft
from state import state
from io import BytesIO
from PIL import Image, ImageOps
from pathlib import Path
from services.prediksi import Prediksi


class PilihGambar:
    def __init__(self):
        self.file_picker = ft.FilePicker()
        self.predict = Prediksi()
        self.jenis_tanaman = state.jenis_tanaman
        self.path = Path(__file__).parent.parent

    async def pilih(self, e):
        try:
            file = await self.file_picker.pick_files(
                allow_multiple=False,
                with_data=True,
                allowed_extensions=["jpg", "png", "jpeg"]
            )

            if file:
                img = Image.open(BytesIO(file[0].bytes))
                img = ImageOps.fit(
                    img,
                    size=(340, 440),
                    method=Image.Resampling.LANCZOS,
                    centering=(0.5, 0.5)
                )
                img.save(f"{self.path}/assets/data/img_pred.png")
                with open(f"{self.path}/assets/data/img_pred.png", "rb") as f:
                    data = f.read()
                state.img_data = data
                self.predict.prediksi(self.jenis_tanaman)
        except Exception as e:
            return