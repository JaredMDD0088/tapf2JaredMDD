# Tap2f app

## Entregables para la Documentación

A continuación se detallan los puntos requeridos para la documentación del Catálogo de Productos Reutilizable (Unidad 2):

### 1. Diagrama de Clases
El sistema se basa en una arquitectura de componentes modulares. A continuación se describe la relación entre las clases principales:

#### Ejemplo de Implementación del Modelo de Datos (`src/main.py`):
```python
# A. Modelo de Datos (Capa de Lógica)
products_data = [
    {
        "id": 1,
        "nombre": "Smartphone Galaxy S24",
        "descripcion": "Pantalla AMOLED de 6.2 pulgadas, 128GB de almacenamiento y cámara de 50MP.",
        "precio": 899.99,
        "ruta_imagen": "product1.png"
    },
    {
        "id": 2,
        "nombre": "Laptop Ultrabook Pro",
        "descripcion": "Procesador Intel i7, 16GB RAM y SSD de 512GB. Ideal para productividad.",
        "precio": 1250.00,
        "ruta_imagen": "product2.png"
    }
    # ... otros productos
]
```

#### Diagrama:

- **Clase `main.py` (Controlador Principal):** Orquestador de la aplicación que configura la página (`ft.Page`), define el modelo de datos (lista de diccionarios) y gestiona el layout principal (`ft.Row` con `wrap=True`).
- **Clase `CustomCard` (Componente de Interfaz):** Clase personalizada que encapsula la lógica visual y estructural de un producto individual.

```mermaid
classDiagram
    class Page {
        +title: String
        +theme_mode: Enum
        +add(Control)
    }
    class CustomCard {
        +product_id: int
        +nombre: String
        +descripcion: String
        +precio: float
        +ruta_imagen: String
        +on_add_click: Function
        +__init__()
    }
    class main {
        +products_data: List
        +add_to_cart(e)
    }
    Page --> CustomCard : Contiene
    main --> Page : Configura
    main --> CustomCard : Instancia
    CustomCard --|> Container : Hereda de
```

### 2. Explicación de la Herencia
Para este proyecto se implementó el componente reutilizable `CustomCard` en el archivo `src/components/CustomCard.py`. 

#### Código del Componente Reutilizable (`src/components/CustomCard.py`):
```python
import flet as ft

class CustomCard(ft.Container):
    def __init__(self, product_id, nombre, descripcion, precio, ruta_imagen, on_add_click=None):
        super().__init__()
        # Configuración del Contenedor Principal (Requerimiento B)
        self.width = 250
        self.border_radius = 12
        self.bgcolor = ft.Colors.WHITE
        self.padding = 10
        self.shadow = ft.BoxShadow(spread_radius=1, blur_radius=10, color="black,0.1")

        # Cuerpo de Texto y Otros Elementos
        self.content = ft.Column(
            controls=[
                ft.Image(src=ruta_imagen, width=230, height=180, fit="contain"),
                ft.Text(value=nombre, weight=ft.FontWeight.BOLD, size=16),
                ft.Text(value=descripcion, size=12, color=ft.Colors.GREY_700),
                ft.Text(value=f"${precio:,.2f}", size=18, color=ft.Colors.GREEN_700),
                ft.Row([
                    ft.IconButton(icon=ft.Icons.FAVORITE_BORDER),
                    ft.Button(text="Agregar", on_click=on_add_click)
                ])
            ]
        )
```

- **Herencia Directa:** La clase `CustomCard` hereda de `flet.Container` (`ft.Container`).
- **Ventajas de la Herencia:** 
    - **Encapsulamiento:** Todas las propiedades de diseño (bordes redondeados `border_radius=12`, sombras `BoxShadow`, rellenos `padding=10`) están contenidas dentro de la clase.
    - **Extensibilidad:** Al ser un `Container`, hereda métodos y atributos que permiten manipular su comportamiento visual sin reescribir código base de Flet.
    - **Reutilización:** Permite instanciar múltiples tarjetas en el bucle principal de `main.py` pasando simplemente los argumentos del producto.

### 3. Gestión de Recursos e Interfaz (GUI)
La aplicación gestiona recursos estáticos y configura la interfaz de la siguiente manera:

#### Punto de Entrada y Configuración (`src/main.py`):
```python
def main(page: ft.Page):
    # Configuración de la Ventana (GUI)
    page.title = "Mi Tienda Tecnológica - Catálogo"
    page.bgcolor = ft.Colors.GREY_100
    
    # Layout responsivo con envoltura
    catalog_container = ft.Row(wrap=True, spacing=20)
    
    for p in products_data:
        card = CustomCard(
            nombre=p["nombre"],
            precio=p["precio"],
            ruta_imagen=p["ruta_imagen"]
        )
        catalog_container.controls.append(card)

    page.add(catalog_container)

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
```

- **Configuración:** En el punto de entrada de la aplicación (`ft.run`), se especifica el parámetro `assets_dir="assets"`.
- **Estructura:** Las imágenes se encuentran físicamente en `src/assets/`.
- **Referencia en Código:** Flet mapea automáticamente la ruta, por lo que en el modelo de datos solo se requiere el nombre del archivo (ej. `"product1.png"`) para que el control `ft.Image(src=ruta_imagen)` lo localice correctamente.

### 4. Capturas de Pantalla
La interfaz presenta un diseño responsivo que adapta las tarjetas de productos al ancho de la ventana gracias al uso de `ft.Row(wrap=True)`.

- **Vista General:** Encabezado "TECNOSHOP" seguido de la cuadrícula de productos.
- <img width="1915" height="876" alt="image" src="https://github.com/user-attachments/assets/f316d921-3e25-41ee-bfdb-ea07245a328e" />

- **Detalle de Tarjeta:** Imagen superior, título en negrita, descripción breve, precio en color verde y botones de acción (Favorito y Agregar).
- <img width="660" height="526" alt="image" src="https://github.com/user-attachments/assets/5d0e3f18-77bb-4e22-9679-79305ee30aa2" />
