from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


def test_checkout_exitoso(driver):
    """Prueba End-to-End (flujo completo): inicia sesión, agrega un producto,
    completa los datos de envío y valida la confirmación de la orden.
    """
    logger.info("Iniciando prueba de checkout exitoso (E2E)")

    # =====================================================================
    # 1. ARRANGE (Preparación de Page Objects y estado previo en el carrito)
    # =====================================================================
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    logger.info("Login exitoso con standard_user")

    inventory_page.agregar_producto("Sauce Labs Backpack")
    inventory_page.ir_al_carrito()
    cart_page.hacer_click_checkout()
    logger.info("Producto agregado y navegación hacia checkout completada")

    # =====================================================================
    # 2. ACT (Carga de datos de envío y confirmación de compra)
    # =====================================================================
    checkout_page.completar_datos_envio("Leandro", "Torres", "1684")
    logger.info("Datos de envío completados")

    checkout_page.hacer_click_continuar()
    checkout_page.hacer_click_finalizar()
    logger.info("Orden finalizada")

    # =====================================================================
    # 3. ASSERT (Verificación del mensaje final de compra)
    # =====================================================================
    assert checkout_page.obtener_mensaje_confirmacion() == "Thank you for your order!"
    logger.info("Confirmación de compra validada correctamente")


def test_checkout_datos_incompletos(driver):
    """Escenario negativo: verifica que el sistema impida avanzar y muestre
    un mensaje de error si se intenta continuar sin completar el nombre.
    """
    logger.info("Iniciando prueba negativa de checkout con datos incompletos")

    # =====================================================================
    # 1. ARRANGE (Preparación hasta llegar al formulario de checkout)
    # =====================================================================
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    inventory_page.agregar_producto("Sauce Labs Backpack")
    inventory_page.ir_al_carrito()
    cart_page.hacer_click_checkout()

    # =====================================================================
    # 2. ACT (Intentamos continuar dejando el formulario vacío)
    # =====================================================================
    checkout_page.hacer_click_continuar()
    logger.info("Intento de continuar con formulario vacío ejecutado")

    # =====================================================================
    # 3. ASSERT (Validamos el mensaje de error esperado en pantalla)
    # =====================================================================
    assert "First Name is required" in checkout_page.obtener_mensaje_error()
    logger.info("Mensaje de validación de campo obligatorio verificado")