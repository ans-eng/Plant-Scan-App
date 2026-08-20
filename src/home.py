import flet as ft
import os
from dotenv import load_dotenv
from state import state

load_dotenv()

class Home:
    def __init__(self, page: ft.Page):
        self.page = page

        self.panel = ft.Column(
            expand=True,
            spacing=20,
        )

        self.body_contain = ft.Container(
            expand=True,
            padding=12
        )

        self.textBox = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        value=os.getenv("TITLE_BOX"),
                        weight=ft.FontWeight.W_900,
                        size=35,
                        text_align="center",
                        font_family="helvetica",
                        color="#000000"
                    ),
                    ft.Text(
                        value=os.getenv("SUBTITLE_BOX"),
                        size=16,
                        color="#000000",
                        font_family="helvetica",
                        text_align="center"
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            alignment=ft.Alignment.CENTER
        )

        self.featureList = ft.Container(
            content=ft.Container(
                content=ft.ResponsiveRow(
                    controls=[
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Container(
                                        width=100,
                                        height=100,
                                        bgcolor="#f8cecc",
                                        border=ft.border.Border.all(2, "#b85450"),
                                        border_radius=ft.border_radius.BorderRadius.all(8),
                                        expand=False,
                                        padding=10,
                                        on_click=lambda e: self.go_to_scan(e, "jackfruit"),
                                        on_hover=ft.MouseCursor.CLICK,
                                        content=ft.Image(
                                            src=f"icons/jackfruit.png",
                                            fit=ft.BoxFit.CONTAIN,
                                        )
                                    ),
                                    ft.Text(
                                        value="Nangka",
                                        color="#000000",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            col={"xs":4, "sm":3}
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Container(
                                        width=100,
                                        height=100,
                                        bgcolor="#d5e8d4",
                                        border=ft.border.Border.all(2, "#82b366"),
                                        border_radius=ft.border_radius.BorderRadius.all(8),
                                        expand=False,
                                        on_click=lambda e: self.go_to_scan(e, "guava"),
                                        on_hover=ft.MouseCursor.CLICK,
                                        content=ft.Image(
                                            src="icons/fruit.png",
                                            fit=ft.BoxFit.CONTAIN,
                                        ),
                                        padding=10
                                    ),
                                    ft.Text(
                                        value="Jambu",
                                        color="#000000",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            col={"xs":4, "sm":3},
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Container(
                                        width=100,
                                        height=100,
                                        bgcolor="#dae8fc",
                                        border=ft.border.Border.all(2, "#6c8ebf"),
                                        col={"xs":4, "sm":3},
                                        border_radius=ft.border_radius.BorderRadius.all(8),
                                        expand=False,
                                        on_click=lambda e: self.go_to_scan(e, "mango"),
                                        on_hover=ft.MouseCursor.CLICK,
                                        content=ft.Image(
                                            src="icons/mango.png",
                                            fit=ft.BoxFit.CONTAIN,
                                        ),
                                        padding=10
                                    ),
                                    ft.Text(
                                        value="Mangga",
                                        color="#000000",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            col={"xs":4, "sm":3},
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Container(
                                        width=100,
                                        height=100,
                                        bgcolor="#ffe6cc",
                                        border=ft.border.Border.all(2, "#d79b00"),
                                        col={"xs":4, "sm":3},
                                        border_radius=ft.border_radius.BorderRadius.all(8),
                                        expand=False,
                                        on_click=lambda e: self.go_to_scan(e, "olive"),
                                        on_hover=ft.MouseCursor.CLICK,
                                        content=ft.Image(
                                            src="icons/olives.png",
                                            fit=ft.BoxFit.CONTAIN,
                                        ),
                                        padding=10
                                    ),
                                    ft.Text(
                                        value="Zaitun",
                                        color="#000000",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            col={"xs":4, "sm":3},
                        ),
                    ]
                ),
                bgcolor="#ffffff",
                padding=12,
                expand_loose=True,
                border_radius=ft.border_radius.BorderRadius.all(10),
                border=ft.Border.all(1, "#000000")
            )
        )

        self.scanBtn = ft.Container(
            content=ft.Button(
                content="Mulai Scan Gambar",
                bgcolor="#1ba1b2",
                style=ft.ButtonStyle(
                    color="#ffffff",
                    shape=ft.RoundedRectangleBorder(
                        radius=5,
                    ),
                    mouse_cursor=ft.MouseCursor.CLICK
                ),
                height=50,
                on_click=lambda e: self.go_to_scan(e)
            ),
            alignment=ft.alignment.Alignment.CENTER
        )

        self.body_contain.content = ft.Column(
            controls=[
                self.textBox,
                self.featureList,
                self.scanBtn
            ],
            expand=True,
            spacing=30
        )
        self.panel.controls = [self.body_contain]
        self.panel.scroll = ft.ScrollMode.HIDDEN

    def go_to_scan(self, e, jenis_tanaman: str| None = None):
        if self.page.web or str(self.page.platform).split(".")[1].lower() in ("android", "ios"):
            ft.context.page.navigate(f"/scan/{jenis_tanaman}")
        else:
            self.page.show_dialog(
                ft.AlertDialog(
                    icon=ft.Icon(
                        icon=ft.Icons.ERROR_OUTLINE,
                        size=40
                    ),
                    icon_color="#ff9e0c",
                    title=ft.Text(
                        value="Peringatan",
                        color="#ff9e0c",
                        font_family="helvetica",
                        weight=ft.FontWeight.BOLD,
                        text_align="center"
                    ),
                    content=ft.Text(
                        value="Fitur scan tidak didukung pada sistem operasi Linux.",
                        text_align="center"
                    ),
                    shadow_color="#111111",
                    shape=ft.RoundedRectangleBorder(radius=12),
                    adaptive=True,
                    scrollable=True
                )
            )