import flet as ft
import asyncio
from src.home import Home
from src.details_diag import DetailDiagnosis
from src.crop_gambar import CropGambar
from services.scanning import Scanning
from components.components import Components


@ft.component
def HomeView():
    page = ft.context.page
    ui_home = Home(page)
    return ft.View(
        route="/",
        can_pop=False,
        appbar=ft.AppBar(
            title=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Image(
                            src="icons/fruits.png",
                            fit=ft.BoxFit.CONTAIN
                        ),
                        width=30,
                        height=30,
                        bgcolor="#ff0000",
                        border_radius=ft.border_radius.BorderRadius.all(50)
                    ),
                    ft.Text(
                        value="PlantScan",
                        weight=ft.FontWeight.BOLD
                    )
                ]
            ),
            bgcolor="#000000",
        ),
        controls=[
            ui_home.panel
        ],
        bgcolor="#bac8d3",
        padding=0
    )


@ft.component
def ScanningView():
    page = ft.context.page
    ui_scanning = Scanning()

    async def run():
        try:
            await ui_scanning.get_cameras()
            await ui_scanning.init_camera()
        except RuntimeError:
            return
    
    page.run_task(run)

    return ft.View(
        route="/scan",
        controls=[
            ui_scanning.panel,
        ],
        bgcolor="#363636",
        padding=0
    )

@ft.component
def CropView():
    page = ft.context.page
    components = Components()
    ui_crop = CropGambar(page, components.img_data)
    return ft.View(
        route="/crop",
        controls=[
            ui_crop.panel
        ],
        padding=0,
        bgcolor="#363636"
    )


@ft.component
def DiagnosisView():
    page = ft.context.page
    ui_diagnosis = DetailDiagnosis(page)
    return ft.View(
        route="/diagnosis",
        appbar=ft.AppBar(
            title=ft.Text(
                value="Diagnosis",
                weight=ft.FontWeight.BOLD
            )
        ),
        controls=[
            ui_diagnosis.panel
        ],
        padding=0
    )


@ft.component
def App():
    return ft.Router(
        [
            ft.Route(
                component=HomeView,
                children=[
                    ft.Route(
                        path="scan",
                        component=ScanningView,
                    ),
                    ft.Route(
                        path="diagnosis",
                        component=DiagnosisView,
                    ),
                    ft.Route(
                        path="crop",
                        component=CropView,
                    ),
                ],
            ),
        ],
        manage_views=True,
    )


if __name__ == "__main__":
    ft.run(lambda page: page.render_views(App))