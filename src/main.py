"""
Module: Modern UX/UI Dashboard
Description: A professional, responsive dashboard built with Flet (Flutter-based).
Author: [Diego Luerino]
"""

import flet as ft

# Configuración de Marca y Colores (Separado para fácil mantenimiento)
THEME = {
    "primary": "#D4AF37",  # Gold
    "bg_dark": "#0F0F0F",
    "bg_surface": "#1A1A1A",
    "border": "#333333",
    "accent": "#E63946"    # Red
}

class DashboardApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Business Intelligence Dashboard"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.bgcolor = THEME["bg_dark"]
        self.page.padding = 0
        self.page.window_width = 1200
        self.page.window_height = 800
        
        self.setup_components()
        self.build_ui()

    def setup_components(self):
        """Inicializa los componentes de la interfaz."""
        # Botón Genérico Reutilizable (Demuestra modularidad)
        self.nav_button = lambda text, icon, action: ft.TextButton(
            content=ft.Row([ft.Icon(icon, size=20), ft.Text(text, size=16)]),
            on_click=action,
            style=ft.ButtonStyle(color=ft.colors.WHITE70)
        )

    def create_card(self, content):
        """Contenedor estilizado para secciones (UX Design)."""
        return ft.Container(
            content=content,
            padding=20,
            border_radius=15,
            bgcolor=THEME["bg_surface"],
            border=ft.border.all(1, THEME["border"]),
        )

    def build_ui(self):
        """Construye la estructura principal (Layout)."""
        
        # 1. Header Section
        header = ft.Container(
            content=ft.Column([
                ft.Text("DATA ANALYTICS PLATFORM", size=32, weight="bold", color=THEME["primary"]),
                ft.Text("SYSTEM v2.0", size=12, color=THEME["primary"], italic=True),
            ], horizontal_alignment="center"),
            padding=30
        )

        # 2. Professional Navbar
        self.navbar = ft.Container(
            content=ft.Row([
                self.nav_button("DASHBOARD", ft.icons.DASHBOARD, lambda _: self.navigate("home")),
                self.nav_button("INVENTORY", ft.icons.INVENTORY_2, lambda _: self.navigate("inventory")),
                self.nav_button("IMPORT DATA", ft.icons.UPLOAD_FILE, lambda _: self.navigate("import")),
                self.nav_button("REPORTS", ft.icons.ANALYTICS, lambda _: self.navigate("reports")),
            ], alignment="center", spacing=20),
            padding=10,
            border_radius=30,
            bgcolor=THEME["bg_surface"],
            border=ft.border.all(1, THEME["border"])
        )

        # 3. View Sections (Equivalente a tus sec_inicio, sec_constructor)
        self.sec_home = ft.Column([
            ft.Text("OVERVIEW", size=24, weight="bold"),
            self.create_card(ft.Text("Gráficos o Lista de Datos aquí...")),
        ], visible=True, expand=True)

        self.sec_inventory = ft.Column([
            ft.Text("RESOURCE MANAGEMENT", size=24, weight="bold"),
            self.create_card(ft.Column([
                ft.TextField(label="Item Name", border_color=THEME["primary"]),
                ft.Dropdown(label="Category", options=[ft.dropdown.Option("Weapon"), ft.dropdown.Option("Armor")]),
                ft.ElevatedButton("SAVE CHANGES", bgcolor=THEME["accent"], color="white")
            ], spacing=15))
        ], visible=False, expand=True)

        # Main Layout Assembly
        self.main_content = ft.Container(
            content=ft.Column([self.sec_home, self.sec_inventory]),
            padding=40,
            expand=True
        )

        self.page.add(
            header,
            ft.Row([self.navbar], alignment="center"),
            ft.Divider(color=THEME["border"], height=40),
            self.main_content
        )

    def navigate(self, route):
        """Lógica de navegación SPA (Clean logic)."""
        self.sec_home.visible = (route == "home")
        self.sec_inventory.visible = (route == "inventory")
        self.page.update()

if __name__ == "__main__":
    ft.app(target=DashboardApp)