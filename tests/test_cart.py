import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_productos_json


# Parametrizamos el test para que Pytest ejecute una prueba independiente
# por cada producto definido en el archivo externo data/products.json
@pytest.mark.parametrize("producto", read_productos_json())
def test_cart(driver, producto):
    """Valida que cada producto del JSON pueda agregarse al carrito y que
    su nombre y precio coincidan exactamente con los datos esperados.
    """
    logger.info("Iniciando prueba de carrito para: %s", producto["nombre"])

    # =====================================================================
    # 1. ARRANGE (Preparación de Page Objects y estado inicial)
    # =====================================================================
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    logger.info("Login exitoso con standard_user")

    # =====================================================================
    # 2. ACT (Acciones del usuario en el inventario y el carrito)
    # =====================================================================
    # Seleccionamos y agregamos el producto usando su nombre desde el JSON
    inventory_page.agregar_producto(producto["nombre"])
    logger.info("Producto '%s' agregado al carrito", producto["nombre"])

    # Verificamos que el contador visual del carrito se actualice a '1'
    assert inventory_page.obtener_contador_carrito() == "1"

    # Navegamos hacia la pantalla del carrito (cart.html)
    inventory_page.ir_al_carrito()
    logger.info("Navegación hacia el carrito completada")

    # =====================================================================
    # 3. ASSERT (Verificaciones contra los datos de prueba del JSON)
    # =====================================================================
    # Validamos que tanto el nombre como el precio numérico coincidan
    assert cart_page.obtener_nombre_producto() == producto["nombre"]
    assert cart_page.obtener_precio_producto() == producto["precio"]
    logger.info("Validación de nombre y precio exitosa para '%s'", producto["nombre"])