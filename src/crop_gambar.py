import flet as ft
import base64

class CropGambar:
    def __init__(self, page: ft.Page = None):
        self.panel = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        expand=True
                    )
                ]
            ),
            expand=True
        )