import flet as ft

# Definición de la clase reutilizable CustomCard que hereda de ft.Container
class CustomCard(ft.Container):
    """
    Componente personalizado para mostrar la tarjeta de un producto en el catálogo.
    Hereda de ft.Container para permitir un diseño visual con bordes, sombras y márgenes.
    """
    def __init__(self, product_id, nombre, descripcion, precio, ruta_imagen, on_add_click=None):
        super().__init__()
        # Propiedades del Contenedor Principal (Requerimiento B)
        self.width = 250                # Ancho fijo
        self.border_radius = 12         # Bordes redondeados
        self.bgcolor = ft.Colors.WHITE  # Color de fondo blanco
        self.padding = 10               # Relleno interno
        self.shadow = ft.BoxShadow(     # Sombra sutil
            spread_radius=1,
            blur_radius=10,
            color="black,0.1",
            offset=ft.Offset(0, 5)
        )

        # Almacenamos el ID para futuras acciones (como agregar al carrito)
        self.product_id = product_id

        # Área de Imagen (Requerimiento B)
        # Se asume que las imágenes están en la carpeta /assets
        self.image_display = ft.Image(
            src=ruta_imagen,
            width=230,
            height=180,
            fit="contain",    # Ajusta la imagen sin deformarla
            border_radius=8
        )

        # Cuerpo de Texto (Requerimiento B)
        self.title_text = ft.Text(
            value=nombre,
            weight=ft.FontWeight.BOLD,  # Título en negritas
            size=16
        )

        self.description_text = ft.Text(
            value=descripcion,
            size=12,                    # Fuente pequeña
            color=ft.Colors.GREY_700,
            max_lines=2,                # Limita a 2 líneas para uniformidad
            overflow=ft.TextOverflow.ELLIPSIS # Pone puntos suspensivos si el texto es largo
        )

        self.price_text = ft.Text(
            value=f"${precio:,.2f}",    # Formato de moneda
            size=18,
            weight=ft.FontWeight.W_600,
            color=ft.Colors.GREEN_700   # Precio destacado en verde
        )

        # Barra de Acciones (Requerimiento B)
        self.action_bar = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN, # Espacia los botones uniformemente
            controls=[
                # Botón de Favorito (Visual únicamente)
                ft.IconButton(
                    icon=ft.Icons.FAVORITE_BORDER,
                    icon_color=ft.Colors.PINK,
                    tooltip="Agregar a Favoritos"
                ),
                # Botón de Agregar al Carrito
                ft.Button(
                    content=ft.Text("Agregar"),
                    icon=ft.Icons.ADD_SHOPPING_CART,
                    bgcolor=ft.Colors.BLUE_800,
                    color=ft.Colors.WHITE,
                    on_click=on_add_click # Acción configurable desde afuera
                )
            ]
        )

        # Estructura interna de la tarjeta (Layout Vertical)
        self.content = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                self.image_display,
                ft.Divider(height=5, color=ft.Colors.TRANSPARENT), # Espaciador
                self.title_text,
                self.description_text,
                ft.Divider(height=10, color=ft.Colors.TRANSPARENT), # Espaciador
                self.price_text,
                ft.Divider(height=5, color=ft.Colors.TRANSPARENT), # Espaciador
                self.action_bar
            ]
        )
