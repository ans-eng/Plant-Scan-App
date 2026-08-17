import flet as ft
from io import BytesIO
from PIL import Image
from pathlib import Path
from components.components import Components


class PilihGambar:
    def __init__(self):
        self.file_picker = ft.FilePicker()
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
                ft.context.page.navigate("/crop")
        except RuntimeError:
            return