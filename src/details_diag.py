import flet as ft
import base64
from state import state


class DetailDiagnosis:
    def __init__(self, page: ft.Page, data):
        self.page = page
        self.data = data

        self.panel = ft.Container(
            image=ft.DecorationImage(
                src=base64.b64encode(state.img_data).decode(),
                fit=ft.BoxFit.COVER
            ),
            expand=True,
            padding=0,
        )

        self.body = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Text(
                                    value=f"{self.data[0]['Penyakit']}",
                                    weight=ft.FontWeight.BOLD,
                                    no_wrap=False,
                                    expand=True,
                                    size=30
                                ),
                                ft.Image(
                                    src=base64.b64encode(state.img_data).decode(),
                                    width=100,
                                    height=150
                                )
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        padding=9
                    ),
                    ft.Container(
                        expand=True,
                        padding=12,
                        border_radius=ft.border_radius.BorderRadius(
                            top_left=12,
                            top_right=12,
                            bottom_left=0,
                            bottom_right=0
                        ),
                        bgcolor="#ffffff"
                    )
                ],
                expand=True
            ),
            bgcolor=ft.Colors.with_opacity(.7, "#000000"),
        )

        self.details = ft.ListView(
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="Deskripsi",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['Deskripsi']}",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="Gejala",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['Gejala']}",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="Penyebab",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['Penyebab']}",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="Solusi",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['Solusi']}",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                )
            ],
            expand=True
        )

        self.body.content.controls[1].content = self.details
        self.panel.content = self.body