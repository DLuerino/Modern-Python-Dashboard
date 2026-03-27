import flet as ft
from datetime import datetime

# --- PALETA DE COLORES (Professional Business Style) ---
BG_COLOR = "#F4F7FC"  # Un gris/azul súper clarito para el fondo
TEXT_COLOR = "#2C3E50"  # Un gris oscuro para el texto
PRIMARY_COLOR = "#3498DB"  # Azul para los acentos (botones, bordes)
CARD_COLOR = ft.colors.WHITE  # Widgets principales en blanco
SIDEBAR_COLOR = ft.colors.WHITE  # Sidebar en blanco o clarito

# --- WIDGET REUTILIZABLE: Tarjeta de Métrica (Como en tu imagen) ---
def metric_card(title, value, unit, icon):
    return ft.Card(
        elevation=4, # <--- Sombra profesional (M3 elevation)
        content=ft.Container(
            padding=20,
            content=ft.Column(
                [
                    ft.Row(
                        [ft.Icon(icon, color=PRIMARY_COLOR), ft.Text(title, size=16, weight="w600", color=TEXT_COLOR)],
                        alignment=ft.MainAxisAlignment.START,
                        spacing=10
                    ),
                    ft.Divider(color=ft.colors.GREY_300),
                    ft.Row(
                        [
                            ft.Text(value, size=32, weight="bold", color=TEXT_COLOR),
                            ft.Text(unit, size=14, color=ft.colors.GREY_600)
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        vertical_alignment=ft.CrossAxisAlignment.END
                    )
                ]
            )
        )
    )

class AnalyticsDashboard:
    def __init__(self, page: ft.Page):
        self.page = page
        self._configure_page()
        self.main_content = self._build_main_content()
        self.sidebar = self._build_sidebar()
        
        # Armamos la estructura de 2 columnas: Sidebar y Contenido
        layout = ft.Row(
            [
                self.sidebar,
                ft.VerticalDivider(width=1, color=ft.colors.GREY_200),
                ft.Container(self.main_content, expand=True) # expand=True para que tome el resto del ancho
            ],
            expand=True # Ocupa todo el alto de la pantalla
        )
        self.page.add(layout)

    def _configure_page(self):
        """Configuración de tema y ventana."""
        self.page.title = "Core Inventory Engine v2.0"
        self.page.bgcolor = BG_COLOR
        self.page.theme_mode = ft.ThemeMode.LIGHT # Modo Claro como en tu referencia
        self.page.theme = ft.Theme(color_scheme_seed=PRIMARY_COLOR)
        # Seteamos márgenes a 0 para que la Sidebar llegue al borde
        self.page.padding = 0 
        self.page.update()

    def _build_sidebar(self):
        """Sidebar profesional (NavigationRail)."""
        return ft.NavigationRail(
            selected_index=0,
            label_type=ft.NavigationRailLabelType.ALL,
            bgcolor=SIDEBAR_COLOR,
            # Definimos los ítems de navegación con iconos
            destinations=[
                ft.NavigationRailDestination(icon=ft.Icons.DASHBOARD_ROUNDED, selected_icon=ft.Icons.DASHBOARD, label="Overview"),
                ft.NavigationRailDestination(icon=ft.Icons.INVENTORY_2_ROUNDED, selected_icon=ft.Icons.INVENTORY_2, label="Inventory"),
                ft.NavigationRailDestination(icon=ft.Icons.UPLOAD_FILE_ROUNDED, selected_icon=ft.Icons.UPLOAD_FILE, label="Import"),
                ft.NavigationRailDestination(icon=ft.Icons.ANALYTICS_ROUNDED, selected_icon=ft.Icons.ANALYTICS, label="Reports"),
            ],
            on_change=lambda e: print(f"Navigating to {e.control.selected_index}"),
        )

    def _build_main_content(self):
        """Contenido principal corregido para Flet M3 (v2.1)."""
        return ft.Container(
            padding=30, # Mucho padding para que respire
            content=ft.Column(
                [
                    # --- Header Profesional ---
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text("Inventory Analytics Dashboard", style=ft.TextThemeStyle.HEADLINE_MEDIUM, color=TEXT_COLOR, weight="bold"),
                                    ft.Text("Business Intelligence Layer v2.0", size=14, color=ft.colors.GREY_600),
                                ],
                                spacing=0
                            ),
                            ft.Container( # Simulación de avatar/fecha
                                content=ft.Row([
                                    ft.Text(f"{datetime.now().strftime('%A, %d %B')}", color=ft.colors.GREY_700),
                                    ft.CircleAvatar(content=ft.Icon(ft.Icons.PERSON, color=ft.colors.WHITE), bgcolor=ft.colors.GREY_500)
                                ], spacing=15),
                                padding=ft.padding.all(10),
                                border=ft.border.all(1, ft.colors.GREY_300),
                                border_radius=25,
                                bgcolor=CARD_COLOR
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    
                    ft.Divider(height=40, color=ft.colors.TRANSPARENT), # Espaciador invisible

                    # --- Sección de KPIs (Usando cards) ---
                    ft.Text("Core Metrics", style=ft.TextThemeStyle.TITLE_LARGE, color=TEXT_COLOR, weight="w600"),
                    ft.Row(
                        [
                            metric_card("Total Value", "$2.5M", "Est.", ft.Icons.ATTACH_MONEY),
                            metric_card("Inventory Level", "25,480", "Units", ft.Icons.INVENTORY),
                            metric_card("System Health", "99.8%", "OK", ft.Icons.BOLT),
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        spacing=20
                    ),
                    
                    ft.Divider(height=50, color=ft.colors.TRANSPARENT),

                    # --- Lista de Productos (CORREGIDA CON FT.CARD) ---
                    ft.Text("Inventory Management", style=ft.TextThemeStyle.TITLE_LARGE, color=TEXT_COLOR, weight="w600"),
                    
                    # CORRECCIÓN: Envolvemos el Container en un Card para darle elevation
                    ft.Card(
                        elevation=3,
                        content=ft.Container(
                            bgcolor=CARD_COLOR,
                            border_radius=15,
                            padding=20,
                            content=ft.Column(
                                [
                                    ft.TextField(
                                        label="Search Item or Category",
                                        icon=ft.Icons.SEARCH,
                                        border=ft.InputBorder.OUTLINE,
                                        border_radius=20,
                                        bgcolor=ft.colors.GREY_100,
                                        color=TEXT_COLOR,
                                        focused_border_color=PRIMARY_COLOR
                                    ),
                                    ft.DataTable(
                                        columns=[
                                            ft.DataColumn(ft.Text("Item Name")),
                                            ft.DataColumn(ft.Text("Category")),
                                            ft.DataColumn(ft.Text("Rarity")),
                                            ft.DataColumn(ft.Text("Actions"), numeric=True),
                                        ],
                                        # (Asegurate de que estas líneas también tengan el icon_color corregido)
                                        rows=[
                                            ft.DataRow(cells=[ft.DataCell(ft.Text("Grandfather Sword")), ft.DataCell(ft.Text("Weapon")), ft.DataCell(ft.Text("Unique")), ft.DataCell(ft.IconButton(ft.Icons.EDIT, icon_color=PRIMARY_COLOR))]),
                                            ft.DataRow(cells=[ft.DataCell(ft.Text("Harlequin Crest")), ft.DataCell(ft.Text("Head")), ft.DataCell(ft.Text("Unique")), ft.DataCell(ft.IconButton(ft.Icons.EDIT, icon_color=PRIMARY_COLOR))]),
                                        ],
                                    )
                                ],
                                spacing=15
                            )
                        )
                    ),
                    # Botón principal estilizado
                    ft.Container(height=30),
                    ft.Row(
                        [
                            # (Este botón suele usar el style=ft.ButtonStyle antiguo, pero vamos a probar si corre)
                            ft.ElevatedButton(
                                "Save System Changes", 
                                icon=ft.Icons.SAVE, 
                                style=ft.ButtonStyle(
                                    color=ft.colors.WHITE, 
                                    bgcolor=PRIMARY_COLOR,
                                    elevation=8
                                )
                            )
                        ],
                        alignment=ft.MainAxisAlignment.END
                    )
                ],
                scroll=ft.ScrollMode.ALWAYS # <--- Soporte de scroll profesional
            )
        )

# --- Punto de Entrada ---
if __name__ == "__main__":
    def main(page: ft.Page):
        dashboard = AnalyticsDashboard(page)
    ft.app(target=main)