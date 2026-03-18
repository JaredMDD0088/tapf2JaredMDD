import flet as ft
from components.CustomCard import CustomCard # Importamos nuestro componente personalizado

def main(page: ft.Page):
    # Configuración General de la Ventana (GUI Requerimiento C)
    page.title = "Mi Tienda Tecnológica - Catálogo"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.bgcolor = ft.Colors.GREY_100
    page.scroll = ft.ScrollMode.AUTO # Habilita scroll si hay muchos productos

    # --- A. Modelo de Datos (Capa de Lógica - Requerimiento A) ---
    # Lista de diccionarios que representan nuestros productos
    products_data = [
        {
            "id": 1,
            "nombre": "Smartphone Galaxy S24",
            "descripcion": "Pantalla AMOLED de 6.2 pulgadas, 128GB de almacenamiento y cámara de 50MP.",
            "precio": 899.99,
            "ruta_imagen": "product1.png" # Nota: Debe estar en src/assets/
        },
        {
            "id": 2,
            "nombre": "Laptop Ultrabook Pro",
            "descripcion": "Procesador Intel i7, 16GB RAM y SSD de 512GB. Ideal para productividad.",
            "precio": 1250.00,
            "ruta_imagen": "product2.png"
        },
        {
            "id": 3,
            "nombre": "Auriculares Cancelación Ruido",
            "descripcion": "Batería de 30 horas y sonido premium con cancelación de ruido activa.",
            "precio": 199.50,
            "ruta_imagen": "product3.png"
        },
        {
            "id": 4,
            "nombre": "Monitor Gaming 27\"",
            "descripcion": "Frecuencia de actualización de 144Hz, resolución 2K y tiempo de respuesta 1ms.",
            "precio": 349.00,
            "ruta_imagen": "product4.png"
        },
        {
            "id": 5,
            "nombre": "Reloj Inteligente Fit",
            "descripcion": "Monitoreo de salud 24/7, GPS integrado y resistencia al agua 5ATM.",
            "precio": 129.99,
            "ruta_imagen": "product5.png"
        }
    ]

    # --- Funciones de Lógica de la Interfaz ---
    def add_to_cart(e):
        # Función que se ejecuta al hacer clic en 'Agregar'
        # Usamos 'e.control' para identificar qué botón disparó el evento
        # En Flet, podemos acceder a los atributos de la instancia si los guardamos
        snack_bar = ft.SnackBar(ft.Text("Producto agregado al carrito con éxito"))
        page.overlay.append(snack_bar)
        snack_bar.open = True
        page.update()

    # --- C. Interfaz de Usuario (GUI - Requerimiento C) ---
    
    # Encabezado (Identidad)
    header = ft.Container(
        content=ft.Column([
            ft.Text("TECNOSHOP", size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
            ft.Text("Tu catálogo de productos electrónicos", size=16, color=ft.Colors.BLUE_GREY_400),
        ]),
        margin=ft.Margin.only(bottom=30)
    )

    # Contenedor de Productos (Layout con envoltura - Requerimiento C)
    # ft.Row con wrap=True permite que las tarjetas bajen a la siguiente fila según el ancho
    catalog_container = ft.Row(
        wrap=True,
        spacing=20,
        run_spacing=20,
        alignment=ft.MainAxisAlignment.START,
    )

    # Poblar el catálogo con los datos
    for p in products_data:
        # Creamos una instancia de nuestra clase CustomCard para cada producto
        card = CustomCard(
            product_id=p["id"],
            nombre=p["nombre"],
            descripcion=p["descripcion"],
            precio=p["precio"],
            ruta_imagen=p["ruta_imagen"], # Flet busca por defecto en la carpeta 'assets' si se configura
            on_add_click=add_to_cart
        )
        catalog_container.controls.append(card)

    # Agregar todo a la página
    page.add(
        header,
        catalog_container
    )

# Punto de entrada de la aplicación
if __name__ == "__main__":
    # Configuración de los recursos estáticos (assets)
    # 'assets_dir' indica dónde buscar las imágenes
    ft.run(main, assets_dir="assets")
