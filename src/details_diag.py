import flet as ft
import base64
from state import state


class DetailDiagnosis:
    def __init__(self, page: ft.Page, data):
        self.page = page
        self.data = data
        self.warna = "#FF0000" if "Tinggi" in self.data[0]["tingkat_urgensi"] else "#FFAF02" \
        if "Sedang" in self.data[0]["tingkat_urgensi"] else "#4ECC14"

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
                                ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            ft.Text(
                                                value=f"{self.data[0]['penyakit']}",
                                                weight=ft.FontWeight.BOLD,
                                                expand=True,
                                                size=30
                                            ),
                                            ft.Container(
                                                content=ft.Text(
                                                    value="Prioritas: ",
                                                    spans=[
                                                        ft.TextSpan(
                                                            text=f"{self.data[0]['tingkat_urgensi']}",
                                                            style=ft.TextStyle(
                                                                bgcolor=self.warna,
                                                            )
                                                        )
                                                    ],
                                                )
                                            )
                                        ]
                                    ),
                                    expand=True
                                ),
                                ft.Image(
                                    src=base64.b64encode(state.img_data).decode(),
                                    width=100,
                                    height=150,
                                    border_radius=ft.border_radius.BorderRadius.all(9)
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
                                value="Deskripsi Fisiologis",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['deskripsi_fisiologis']}",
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
                                value=f"{self.data[0]['gejala']}",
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
                                value="Penyebab Utama",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['penyebab_utama']}",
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
                                value="Tindakan Pencegahan",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['tindakan_pencegahan']}",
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
                                value="Rekomendasi Pengobatan & Pengelolaan",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['pengobatan']}",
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
                                value="Rekomendasi Produk/Bahan Aktif",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['bahan_aktif']}",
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
                                value="Ambang Tindakan",
                                size=28,
                                font_family="helvetica",
                                weight=ft.FontWeight.W_800,
                                color="#000000"
                            ),
                            ft.Text(
                                value=f"{self.data[0]['ambang_tindakan']}",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                ),
            ],
            expand=True
        )

        self.body.content.controls[1].content = self.details
        self.panel.content = self.body