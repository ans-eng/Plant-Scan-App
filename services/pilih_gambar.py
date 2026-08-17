import flet as ft
import base64
from io import BytesIO
from PIL import Image
from pathlib import Path
from src.crop_gambar import CropGambar
from components.components import Components


class PilihGambar:
    def __init__(self):
        self.file_picker = ft.FilePicker()
        self.crop_gambar = CropGambar()
        self.components = Components()
        self.path = Path(__file__).parent.parent

    async def pilih(self, e):
        try:
            file = await self.file_picker.pick_files(
                allow_multiple=False,
                with_data=True,
                allowed_extensions=["jpg", "png", "jpeg"]
            )

            if file:
                self.components.img_data = file[0].bytes
                self.crop_gambar.panel.content.controls[0].content = ft.Image(
                    src=base64.b64encode(file[0].bytes).decode(),
                    fit=ft.BoxFit.CONTAIN
                )
                ft.context.page.navigate("/crop")
        except Exception as e:
            return