# Proyecto Final: Framework de Automatización de Pruebas

![Pruebas automatizadas](https://github.com/pablolospe/proyecto-final-automation-testing-pablo-lospennato/actions/workflows/tests.yml/badge.svg)

**Alumno:** Pablo Xavier Lospennato
**Curso:** Testing QA Automation · Talento Tech 2026

---

## 1. Propósito

Framework de automatización de pruebas en Python que combina:

- **Pruebas de UI** sobre [SauceDemo](https://www.saucedemo.com/) con Selenium WebDriver y el patrón **Page Object Model**.
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con la biblioteca Requests.
- **Datos de prueba externos** (CSV y JSON) con parametrización.
- **Reportes HTML**, **logs** de ejecución y **screenshots automáticos** cuando un test de UI falla.
- **Integración continua** con GitHub Actions.

---

## 2. Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing (fixtures, parametrize, markers, hooks) |
| Selenium WebDriver 4 | Automatización del navegador (Selenium Manager resuelve el ChromeDriver) |
| Requests | Peticiones HTTP para las pruebas de API |
| pytest-html | Reporte HTML con estado, duración, logs y screenshots |
| pytest-check | Validaciones múltiples sin cortar el test en el primer fallo |
| logging (stdlib) | Registro de pasos en archivo y en el reporte |
| Git + GitHub + GitHub Actions | Control de versiones e integración continua |

---

## 3. Estructura del proyecto

```text
proyecto-final-automation-testing-pablo-lospennato/
├── .github/workflows/tests.yml   # CI: ejecuta las pruebas en cada push y guarda los reportes
├── api/
│   └── posts_client.py           # Cliente HTTP de JSONPlaceholder (equivalente al POM para la API)
├── config/
│   └── settings.py               # URLs, timeouts, modo headless, rutas
├── data/
│   ├── usuarios_login.csv        # Usuarios válidos e inválidos para login
│   ├── datos_checkout.json       # Datos de comprador válidos e incompletos
│   └── api_posts.json            # Payloads para POST / PUT
├── pages/                        # Page Object Model
│   ├── base_page.py              # Esperas explícitas y acciones comunes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── checkout_overview_page.py
├── tests/
│   ├── ui/
│   │   ├── test_login.py         # Login exitoso y fallido (CSV)
│   │   ├── test_inventory.py     # Catálogo y ordenamiento
│   │   ├── test_cart.py          # Agregar y remover del carrito
│   │   └── test_checkout.py      # Compra completa y validaciones del formulario (JSON)
│   └── api/
│       └── test_posts.py         # GET, POST, PUT, DELETE, 404 y flujos encadenados
├── utils/
│   ├── data_loader.py            # Lectura de CSV y JSON
│   ├── logger.py                 # Logger del framework
│   └── screenshot.py             # Captura con nombre del test + fecha/hora
├── reports/                      # Se genera al ejecutar
│   ├── reporte.html
│   ├── screenshots/
│   └── logs/ejecucion.log
├── conftest.py                   # Fixtures (driver, login, cliente API) y hook de screenshots
├── pytest.ini                    # Configuración de pytest, reporte, markers y logging
└── requirements.txt
```

### Separación de responsabilidades

- **`pages/`** sabe *cómo* interactuar con cada pantalla (localizadores y acciones).
- **`tests/`** sabe *qué* validar. No contiene localizadores ni llamadas directas a Selenium.
- **`data/`** contiene los datos. Agregar un caso nuevo de login o checkout es agregar una fila al CSV/JSON, sin tocar código.
- **`conftest.py`** maneja setup/teardown: cada test abre su propio navegador, por lo que **los tests son independientes** entre sí.

---

## 4. Instalación

Requisitos: **Python 3.10+** y **Google Chrome**.

```bash
git clone https://github.com/pablolospe/proyecto-final-automation-testing-pablo-lospennato.git
cd proyecto-final-automation-testing-pablo-lospennato

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

No hace falta descargar ChromeDriver: Selenium Manager lo resuelve automáticamente.

---

## 5. Ejecución de las pruebas

| Comando | Qué ejecuta |
|---|---|
| `pytest` | Todas las pruebas (UI + API) y genera el reporte |
| `pytest -m ui` | Solo pruebas de interfaz |
| `pytest -m api` | Solo pruebas de API |
| `pytest -m negativo` | Solo escenarios negativos |
| `pytest tests/ui/test_login.py` | Un archivo puntual |
| `pytest -k compra_completa` | Tests cuyo nombre contiene el texto |
| `HEADLESS=true pytest` | Chrome sin ventana (como en CI) |

### Casos de prueba

**UI (SauceDemo)**

| Test | Escenario | Datos |
|---|---|---|
| `test_login_exitoso` | Login válido redirige al inventario | CSV |
| `test_login_fallido` | Credenciales inválidas, usuario bloqueado, usuario vacío, password vacío | CSV · **negativo** |
| `test_catalogo_elementos_principales` | Título, productos, menú, filtro, nombre y precio del primero | — |
| `test_ordenar_por_precio` / `test_ordenar_por_nombre` | El filtro ordena correctamente | parametrize |
| `test_agregar_producto_al_carrito` | Badge = 1 y producto en el carrito | — |
| `test_remover_producto_del_carrito` | Carrito vacío y badge desaparece | — |
| `test_compra_completa` | Flujo E2E hasta "Thank you for your order!" | JSON |
| `test_checkout_datos_incompletos` | Campos obligatorios vacíos muestran error | JSON · **negativo** |

**API (JSONPlaceholder)**

| Test | Método | Validación |
|---|---|---|
| `test_listar_posts` | GET | 200, 100 elementos, esquema de cada post |
| `test_obtener_post_por_id` | GET | 200, id correcto, esquema |
| `test_obtener_post_inexistente` | GET | **404** y cuerpo vacío · **negativo** |
| `test_filtrar_posts_por_usuario` | GET | Todos los posts pertenecen al usuario |
| `test_crear_post` | POST | 201, datos enviados reflejados, id generado |
| `test_actualizar_post` | PUT | 200 y campos modificados |
| `test_eliminar_post` | DELETE | 200 y cuerpo vacío |
| `test_flujo_usuario_posts_comentarios` | GET → GET → GET | Encadenado: usuario → sus posts → comentarios |
| `test_flujo_crear_y_verificar_post` | POST → PUT → GET | Encadenado usando la respuesta del POST |

> JSONPlaceholder es una API simulada: responde a POST/PUT/DELETE pero no persiste los cambios. Por eso el flujo "crear y luego obtener" valida explícitamente que el GET del recurso creado devuelva 404.

---

## 6. Interpretación de los reportes

Todo se genera en la carpeta `reports/` después de cada ejecución.

### Reporte HTML: `reports/reporte.html`

```bash
open reports/reporte.html      # macOS
start reports\reporte.html     # Windows
```

- **Encabezado:** fecha, duración total y entorno (Python, plugins).
- **Resumen:** cantidad de tests `Passed`, `Failed`, `Skipped`, `Error`. Se puede hacer click en cada estado para filtrar.
- **Tabla de resultados:** una fila por test (cada combinación de datos parametrizados es una fila distinta) con su **resultado** y **duración**.
- **Detalle de cada test** (click en la fila): logs capturados con los pasos ejecutados y, si falló, el traceback del error.
- **Tests de UI fallidos:** incluyen el **screenshot embebido** del momento exacto del fallo y la ruta del archivo PNG.

### Screenshots: `reports/screenshots/`

Solo se generan cuando un test de UI falla. Nombre: `<nombre_del_test>_<AAAAMMDD_HHMMSS>.png`

Ejemplo: `test_compra_completa_Lucas-Ramirez_20261201_153045.png`

### Log: `reports/logs/ejecucion.log`

Registro cronológico de toda la ejecución (se sobrescribe en cada corrida):

```text
2026-12-01 15:30:41 [INFO    ] conftest - === Iniciando test: test_login_exitoso[standard_user-secret_sauce-Products] ===
2026-12-01 15:30:42 [INFO    ] LoginPage - Abriendo URL: https://www.saucedemo.com/
2026-12-01 15:30:43 [INFO    ] LoginPage - Login con usuario 'standard_user'
2026-12-01 15:30:44 [INFO    ] PostsClient - GET https://jsonplaceholder.typicode.com/posts/1
2026-12-01 15:30:44 [INFO    ] PostsClient - -> 200 (85 ms)
2026-12-01 15:30:50 [ERROR   ] conftest - Test FALLIDO: tests/ui/test_checkout.py::test_compra_completa[...]
```

Para depurar un fallo: buscar `ERROR` en el log, ver los pasos previos de ese test y abrir el screenshot correspondiente.

### GitHub Actions

Cada `push` ejecuta las pruebas en Chrome headless. En la pestaña **Actions** del repositorio → ejecución → sección **Artifacts** se descarga `reportes-<n>` con el HTML, los screenshots y el log.

---

## 7. Cómo agregar nuevas pruebas

1. **Nueva página:** crear `pages/nueva_page.py` heredando de `BasePage`, definir localizadores como constantes y métodos de acción.
2. **Nuevo test de UI:** crear `tests/ui/test_*.py`, marcar con `pytestmark = pytest.mark.ui` y usar los fixtures `driver` o `usuario_logueado`.
3. **Nuevos datos:** agregar filas a los CSV/JSON de `data/`; los tests parametrizados las toman automáticamente.
4. **Nuevo endpoint:** agregar un método en `api/posts_client.py` (o un cliente nuevo) y su test en `tests/api/`.
