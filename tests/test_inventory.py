from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


def test_inventory(driver):
    """Valida que el catálogo cargue productos, precios, menú y filtro."""
    logger.info("Iniciando prueba de inventario")
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    logger.info("Login exitoso en test de inventario")

    productos = inventory_page.obtener_productos()
    assert len(productos) > 0

    assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
    assert inventory_page.obtener_precio_primer_producto() == "$29.99"
    assert inventory_page.menu_visible()
    assert inventory_page.filtro_visible()
    logger.info("Validación de catálogo, precios y controles completada")