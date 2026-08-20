import flet as ft
import flet_camera as fc
from state import state
from pathlib import Path
from PIL import Image, ImageOps
from io import BytesIO
from services.pilih_gambar import PilihGambar
from services.prediksi import Prediksi

class Scanning:
    def __init__(self):
        self.cameras = None
        self.jenis_tanaman = state.jenis_tanaman
        self.path = Path(__file__).parent.parent
        self.pilih_gambar = PilihGambar()
        self.predict = Prediksi()
        self.preview = fc.Camera(
            expand=True,
            col={"sm":6, "md":6,"lg":6},
            aspect_ratio=340/440,
            preview_enabled=True,
            content=ft.Container(
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(
                    ft.Icons.CENTER_FOCUS_WEAK_OUTLINED,
                    color=ft.Colors.with_opacity(0.3, ft.Colors.WHITE),
                    size=48,
                ),
            ),
        )
        self.panel = ft.Container(
            expand=True,
            padding=25,
            content=ft.Column(
                [
                    ft.Container(
                        expand=True,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Container(
                            expand_loose=True,
                            border_radius=ft.border_radius.BorderRadius.all(8),
                            content=self.preview
                        )
                    ),
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Container(
                                    content=ft.Image(
                                        src="icons/user.png",
                                        fit=ft.BoxFit.CONTAIN
                                    ),
                                    width=40,
                                    height=40,
                                    border_radius=ft.border_radius.BorderRadius.all(50),
                                    bgcolor="#000000",
                                    on_click=self.pilih_gambar.pilih
                                ),
                                ft.Container(
                                    content=ft.IconButton(
                                        icon=ft.Icons.CAMERA,
                                        icon_color="#000000",
                                        mouse_cursor=ft.MouseCursor.CLICK,
                                        icon_size=30,
                                        on_click=self.take_photo
                                    ),
                                    width=60,
                                    height=60,
                                    border_radius=ft.border_radius.BorderRadius.all(50),
                                    bgcolor="#ffffff"
                                ),
                                ft.Container(
                                    width=40,
                                    height=40,
                                    border_radius=ft.border_radius.BorderRadius.all(50),
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_EVENLY
                        ),
                        alignment=ft.Alignment.CENTER
                    )
                ],
                expand=True
            )
        )

    def has_human_readable_name(self, camera):
            name = camera.name.strip()
            if not name:
                return False
            if name.startswith("com.apple.avfoundation."):
                return False
            return not (":" in name and "." in name)

    def camera_label(self, camera: fc.CameraDescription) -> str:
            if self.has_human_readable_name(camera):
                return camera.name
    
            direction = camera.lens_direction.value.capitalize()
            lens_map = {
                "wide": "Wide",
                "telephoto": "Telephoto",
                "ultraWide": "Ultra Wide",
                "unknown": "Unknown",
            }
            lens_type = lens_map.get(camera.lens_type.value, camera.lens_type.value)
            return f"{direction} ({lens_type})"

    async def get_cameras(self):
        try:
            self.cameras = await self.preview.get_available_cameras()
            seen_labels: dict[str, int] = {}
            for camera in self.cameras:
                label = self.camera_label(camera)
                seen_labels[label] = seen_labels.get(label, 0) + 1
                if seen_labels[label] >= 1:
                    label = f"{label} {seen_labels[label]}"
        except RuntimeError:
            ft.context.page.navigate("/")

    async def init_camera(self, e=None):
        if not self.cameras:
            return
        
        selected_camera = next(
            (c for c in self.cameras),
            # None,
        )
        if not selected_camera:
            return
        await self.preview.initialize(
            description=selected_camera,
            resolution_preset=fc.ResolutionPreset.HIGH,
            enable_audio=True,
            image_format_group=fc.ImageFormatGroup.JPEG,
        )

    async def take_photo(self, e):
        try:
            if not await self.init_camera():
                data = await self.preview.take_picture()
                data = Image.open(BytesIO(data))
                data = ImageOps.fit(
                    data,
                    (340, 440),
                    method=Image.Resampling.LANCZOS,
                    centering=(0.5, 0.5)
                )
                data.save(f"{self.path}/assets/data/img_pred.png")
                with open(f"{self.path}/assets/data/img_pred.png", "rb") as f:
                    data = f.read()
                state.img_data = data
                self.predict.prediksi(self.jenis_tanaman)
        except RuntimeError:
            return