import flet as ft
from io import BytesIO
from PIL import Image
from pathlib import Path
from components.components import Components
from services.prediksi import Prediksi


class PilihGambar:
    def __init__(self):
        self.file_picker = ft.FilePicker()
        self.components = Components()
        self.predict = Prediksi()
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
                img.save(f"{self.path}/assets/data/img_pred.png")
                self.predict.prediksi()
                ft.context.page.navigate("/diagnosis")
        except Exception as e:
            return