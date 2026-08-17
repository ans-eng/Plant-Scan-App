import flet as ft
import base64

class CropGambar:
    def __init__(self, page: ft.Page, img_data):
        self.img_data = img_data
        self.panel = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Image(
                            src=base64.b64encode(img_data).decode(),
                            fit=ft.BoxFit.CONTAIN
                        ),
                        expand=True
                    )
                ]
            ),
            expand=True
        )