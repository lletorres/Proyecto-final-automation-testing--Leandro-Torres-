from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    """Page Object que representa la pantalla del carrito de compras (cart.html)."""

    # =====================================================================
    # SELECTORES (LOCATORS)
    # Usamos '.cart_item' como contenedor padre en los selectores CSS para
    # garantizar que Selenium busque únicamente dentro del carrito y no
    # lea por error elementos con la misma clase de 'inventory.html'.
    # =====================================================================
    NOMBRE_PRODUCTO = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRECIO_PRODUCTO = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        """Inicializa el driver y configura una espera explícita de hasta 10 segundos."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_nombre_producto(self):
        """Espera a que el nombre del producto sea visible en el carrito y devuelve su texto."""
        elemento = self.wait.until(EC.visibility_of_element_located(self.NOMBRE_PRODUCTO))
        return elemento.text

    def obtener_precio_producto(self):
        """Obtiene el precio visible, elimina el signo '$' y lo convierte a número decimal (float)."""
        precio_texto = self.wait.until(EC.visibility_of_element_located(self.PRECIO_PRODUCTO)).text
        # Convertimos a float para poder compararlo directamente con el precio numérico del JSON
        return float(precio_texto.replace("$", ""))

    def hacer_click_checkout(self):
        """Espera a que el botón 'Checkout' sea clickeable y avanza al formulario de compra."""
        self.wait.until(EC.element_to_be_clickable(self.BOTON_CHECKOUT)).click()