import base64
import os
import pathlib
from datetime import datetime

import pytest
import pytest_html
from selenium import webdriver


# =====================================================================
# FIXTURES DE UI (SELENIUM)
# =====================================================================
@pytest.fixture
def driver():
    """Inicializa y cierra el navegador Chrome para cada test de UI."""
    # Configuramos las opciones del navegador antes de abrirlo
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")  # Evita carteles de contraseñas guardadas

    # Si el test corre en GitHub Actions (CI=true), se ejecuta sin interfaz gráfica
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    # Instanciamos el navegador con las opciones configuradas
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    # Espera implícita: busca elementos hasta 10 segundos antes de lanzar error
    driver.implicitly_wait(10)

    # 'yield' entrega el navegador al test y pausa la función hasta que termine
    yield driver

    # Teardown: cierra el navegador al finalizar el test (pase o falle)
    driver.quit()


# =====================================================================
# FIXTURES DE API (REQUESTS)
# =====================================================================
@pytest.fixture
def base_url():
    """Provee la URL base de la API para no repetirla en cada test."""
    return "https://reqres.in/api"


@pytest.fixture
def headers():
    """Provee las cabeceras HTTP necesarias para autenticar las peticiones."""
    return {
        "x-api-key": "pub_5bca5ffc8772df976fcf8970168a1ad219ad499c472afbba2f27085fa4b4ef7d"
    }


# =====================================================================
# HOOK DE REPORTE Y CAPTURAS DE PANTALLA AUTOMÁTICAS
# =====================================================================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura una imagen automáticamente cuando falla un test de UI."""
    # 1. Pausa y espera a que Pytest termine de ejecutar y evaluar el test
    outcome = yield

    # 2. Extrae el resultado detallado de la ejecución del test
    report = outcome.get_result()

    # 3. Filtra el momento exacto:
    # 'when == "call"' evalúa solo la ejecución del test (ignora setup y teardown)
    # 'report.failed' confirma que la prueba falló
    if report.when == "call" and report.failed:

        # 4. Rescata el navegador desde los argumentos inyectados en el test
        driver = item.funcargs.get("driver")

        # 5. Verifica que exista un 'driver' activo:
        # Si falla un test de API (que no usa Selenium), 'driver' será None
        # y este 'if' evita que el hook se rompa con un AttributeError.
        if driver:
            # 6. Prepara la carpeta de destino (la crea si todavía no existe)
            carpeta = pathlib.Path("reports/screenshots")
            carpeta.mkdir(parents=True, exist_ok=True)

            # 7. Genera fecha y hora actual para cumplir con la consigna y evitar
            # que una captura nueva pise a una anterior del mismo test
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            archivo = carpeta / f"{item.name}_{timestamp}.png"

            # 8. Toma la captura de pantalla y la guarda como archivo PNG
            driver.save_screenshot(str(archivo))

            # 9. Codifica la imagen en Base64 para incrustarla dentro del reporte HTML
            imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.image(imagen, name="Screenshot"))
            report.extras = extras