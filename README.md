# Proyecto Final - Automation Testing

**Alumno:** Pablo Xavier Lospennato  
**Curso:** Testing QA Automation - Talento Tech 2026

Framework de automatización de pruebas en Python con Pytest, Selenium WebDriver (Page Object Model) y Requests.

- **UI:** pruebas sobre [SauceDemo](https://www.saucedemo.com/) (login, inventario, carrito y checkout).
- **API:** pruebas sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) (GET, POST, PUT, DELETE, 404 y flujos encadenados).
- **Datos externos:** CSV y JSON parametrizados en `data/`.
- **Reportes:** reporte HTML con `pytest-html`, logs en archivo y screenshots automáticos cuando falla un test de UI.
- **CI:** ejecución automática con GitHub Actions.

## Tecnologías

- Python 3.10+
- Pytest
- Selenium WebDriver 4
- Requests
- pytest-html
- pytest-check

## Estructura

```text
proyecto-final-automation-testing-pablo-lospennato/
├── .github/workflows/tests.yml
├── api/
│   └── posts_client.py
├── config/
│   └── settings.py
├── data/
│   ├── usuarios_login.csv
│   ├── datos_checkout.json
│   └── api_posts.json
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── checkout_overview_page.py
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_cart.py
│   │   └── test_checkout.py
│   └── api/
│       └── test_posts.py
├── utils/
│   ├── data_loader.py
│   ├── logger.py
│   └── screenshot.py
├── reports/
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Instalación

Requisitos: Python 3.10+ y Google Chrome.

```bash
git clone https://github.com/pablolospe/proyecto-final-automation-testing-pablo-lospennato.git
cd proyecto-final-automation-testing-pablo-lospennato

python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Ejecución

Correr siempre desde la carpeta del proyecto para que tome `pytest.ini`:

```bash
pytest                        # corre todas las pruebas (UI y API)
pytest -m ui                  # solo pruebas de UI
pytest -m api                 # solo pruebas de API
pytest -m negativo            # solo casos negativos
pytest tests/ui/test_login.py # un archivo puntual
HEADLESS=true pytest          # Chrome sin ventana
```

## Casos de prueba cubiertos

**UI (SauceDemo)**
- `test_login_exitoso` / `test_login_fallido`: login válido, credenciales inválidas, usuario bloqueado y campos vacíos (CSV).
- `test_catalogo_elementos_principales`: título, productos, menú, filtro y primer producto.
- `test_ordenar_por_precio` / `test_ordenar_por_nombre`: ordenamiento del catálogo.
- `test_agregar_producto_al_carrito` / `test_remover_producto_del_carrito`: badge y productos en carrito.
- `test_compra_completa` / `test_checkout_datos_incompletos`: flujo completo de compra y validaciones del formulario (JSON).

**API (JSONPlaceholder)**
- `test_listar_posts`, `test_obtener_post_por_id`, `test_filtrar_posts_por_usuario` (GET).
- `test_obtener_post_inexistente` (GET 404).
- `test_crear_post` (POST 201 con `pytest-check`).
- `test_actualizar_post` (PUT 200) y `test_eliminar_post` (DELETE 200).
- `test_flujo_usuario_posts_comentarios` y `test_flujo_crear_y_verificar_post` (peticiones encadenadas).

*(Nota: JSONPlaceholder es una API de prueba que no persiste cambios en POST/PUT/DELETE, por eso el GET posterior al POST devuelve 404).*

## Reportes y logs

Al terminar la ejecución se generan en `reports/`:

- `reports/reporte.html`: resumen con cantidad de tests aprobados/fallidos, duración, logs de cada test y screenshots embebidos si falla algún test de UI.
- `reports/screenshots/`: capturas PNG con nombre del test y fecha/hora (solo en fallos de UI).
- `reports/logs/ejecucion.log`: log completo de la corrida.

Para abrir el reporte HTML:

```bash
open reports/reporte.html      # macOS
start reports\reporte.html     # Windows
```

En GitHub Actions, los reportes y logs de cada ejecución quedan disponibles en la pestaña **Actions** dentro de **Artifacts**.
