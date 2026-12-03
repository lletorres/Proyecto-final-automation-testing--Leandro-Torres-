# Proyecto Final QA Automation Talento Tech - Leandro Torres

# Framework de Automatización de Pruebas (UI + API)

Proyecto Final Integrador desarrollado en Python para automatizar pruebas funcionales de interfaz web (**SauceDemo**) y servicios REST (**ReqRes**), aplicando el patrón de diseño **Page Object Model (POM)**, ejecución guiada por datos externos (`CSV` y `JSON`), generación de reportes visuales e integración continua con **GitHub Actions**.

---

## 1. Propósito del Proyecto

Garantizar la calidad y estabilidad de los flujos críticos de negocio mediante una suite de pruebas automatizadas independientes, repetibles y mantenibles que cubren:

- **Pruebas de UI (8 ejecuciones con Selenium WebDriver):**
  - Inicio de sesión positivo y negativo parametrizado desde archivo externo (`data/users.csv`).
  - Validación de catálogo, precios y controles visuales en inventario (`inventory.html`).
  - Gestión del carrito de compras parametrizada desde archivo externo (`data/products.json`).
  - Flujo completo de compra (_End-to-End_ hasta confirmación final de orden) y validación negativa ante datos de envío incompletos.
- **Pruebas de API (4 ejecuciones con Requests):**
  - Validación de métodos HTTP (`GET`, `POST`, `DELETE`) sobre escenarios exitosos y de error (`404 Not Found`).
  - Verificación en 5 niveles: códigos de estado HTTP, cabeceras (`Content-Type`), estructura del cuerpo JSON, valores esperados y tiempos de respuesta.

---

## 2. Tecnologías Utilizadas

- **Lenguaje:** Python 3.12
- **Framework de Testing:** Pytest
- **Automatización Web (UI):** Selenium WebDriver (con gestión automática de drivers mediante Selenium Manager)
- **Automatización de APIs:** Requests
- **Reportes y Evidencias:** `pytest-html` (reportes HTML autocontenidos con capturas Base64) y módulo nativo `logging`
- **CI/CD:** GitHub Actions
- **Control de Versiones:** Git y GitHub

---

## 3. Estructura del Proyecto

```text
Proyecto-final-automation-testing--Leandro-Torres-/
├── .github/
│   └── workflows/
│       └── ci.yml                 # Pipeline de integración continua en GitHub Actions
├── data/
│   ├── products.json              # Datos de productos para pruebas parametrizadas de carrito
│   └── users.csv                  # Credenciales válidas e inválidas para pruebas de login
├── logs/                          # Archivos .log generados automáticamente en cada ejecución
├── pages/
│   ├── cart_page.py               # Page Object del carrito de compras
│   ├── checkout_page.py           # Page Object del proceso de envío y confirmación
│   ├── inventory_page.py          # Page Object del catálogo de productos
│   └── login_page.py              # Page Object de autenticación
├── reports/
│   ├── screenshots/               # Capturas PNG automáticas ante fallos en UI
│   └── reporte.html               # Reporte visual consolidado de Pytest
├── tests/
│   ├── test_api.py                # Suite de pruebas REST (GET, POST, DELETE, 404)
│   ├── test_cart.py               # Pruebas de carrito parametrizadas con JSON
│   ├── test_checkout.py           # Flujo E2E de compra y validación negativa
│   ├── test_inventory.py          # Verificación de productos y controles del catálogo
│   └── test_login.py              # Pruebas de login parametrizadas con CSV
├── utils/
│   ├── logger.py                  # Configuración centralizada de bitácoras (.log)
│   └── reader.py                  # Funciones de lectura para archivos CSV y JSON
├── .gitignore                     # Exclusión de archivos temporales y caché
├── conftest.py                    # Fixtures globales (driver, base_url, headers) y hook de capturas
├── pytest.ini                     # Configuración por defecto de Pytest y reporte HTML
├── requirements.txt               # Dependencias del proyecto
└── README.md                      # Documentación general del framework
```

---

## 4. Cómo Instalar las Dependencias

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/lletorres/Proyecto-final-automation-testing--Leandro-Torres-.git
   cd Proyecto-final-automation-testing--Leandro-Torres-
   ```

2. **Crear y activar un entorno virtual:**
   - En **macOS / Linux**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   - En **Windows**:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Instalar las librerías requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 5. Cómo Ejecutar las Pruebas

El archivo `pytest.ini` ya configura los parámetros por defecto (`-v -s --html=reports/reporte.html --self-contained-html`), por lo que basta con ejecutar desde la raíz del proyecto:

- **Ejecutar la suite completa (12 pruebas: 8 UI + 4 API):**

  ```bash
  pytest
  ```

- **Ejecutar únicamente las pruebas de interfaz web (UI):**

  ```bash
  pytest tests/test_login.py tests/test_inventory.py tests/test_cart.py tests/test_checkout.py
  ```

- **Ejecutar únicamente las pruebas de API:**

  ```bash
  pytest tests/test_api.py
  ```

- **Ejecutar un archivo de prueba puntual (por ejemplo, checkout):**
  ```bash
  pytest tests/test_checkout.py
  ```

---

## 6. Cómo Interpretar los Reportes Generados

- **Reporte Visual HTML (`reports/reporte.html`):**
  - Al finalizar cada corrida, abrí `reports/reporte.html` en cualquier navegador web.
  - En la sección **Summary** se muestra el total de pruebas ejecutadas, la duración total y el desglose por estado (`Passed` en verde, `Failed` en rojo, `Error` o `Skipped`).
  - En la tabla **Results** podés desplegar cada fila para inspeccionar la salida de consola, el detalle de las aserciones y la traza exacta en caso de fallo.

- **Capturas de Pantalla Automáticas (`reports/screenshots/`):**
  - Ante cualquier fallo en una prueba de UI, el hook `pytest_runtest_makereport` configurado en `conftest.py` captura el estado exacto del navegador y guarda un archivo con formato `nombre_test_AAAAMMDD_HHMMSS.png`.
  - Además, la captura se incrusta directamente en Base64 dentro de la fila del test fallido en `reports/reporte.html`, permitiendo visualizar el error sin depender de archivos externos.

- **Logs de Ejecución (`logs/`):**
  - Cada corrida genera un archivo `log_DDMMAAAA_HHMMSS.log` con el registro cronológico de pasos clave (`INFO` y `ERROR`), indicando fecha, hora, módulo y función ejecutada para facilitar el _debugging_.

- **Artefactos en GitHub Actions (CI/CD):**
  - Cada vez que se realiza un `push` o `pull_request` sobre la rama principal, el pipeline en `.github/workflows/ci.yml` ejecuta la suite completa en Ubuntu (`headless`) y publica el paquete descargable **`reportes-y-logs-ejecucion`** en la pestaña **Actions** del repositorio.
