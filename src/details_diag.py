import flet as ft


class DetailDiagnosis:
    def __init__(self, page: ft.Page):
        self.page = page

        self.panel = ft.Container(
            image=ft.DecorationImage(
                src="images/images.jpeg",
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
                                    value="Jenis Diagnosa",
                                    weight=ft.FontWeight.BOLD,
                                    size=30
                                ),
                                ft.Image(
                                    src="images/images.jpeg",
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
                                value="Times new roman dolor emit asdnn asdnnasd asdjjasd  asdahdadhasd asdhasdhad",
                                color="#000000",
                                size=16,
                            )
                        ],
                    ),
                    margin=ft.Margin(bottom=30)
                ) for i in range(5)
            ],
            expand=True
        )

        self.body.content.controls[1].content = self.details
        self.panel.content = self.body