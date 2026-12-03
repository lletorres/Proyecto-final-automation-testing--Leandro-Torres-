from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """Page Object que encapsula las pantallas del proceso de checkout
    (datos de envío, resumen de compra y confirmación final).
    """

    # =====================================================================
    # SELECTORES (LOCATORS)
    # Agrupar los selectores acá evita repetir strings en los métodos y
    # facilita el mantenimiento si cambia algún atributo en el HTML
    # =====================================================================
    INPUT_NOMBRE = (By.ID, "first-name")
    INPUT_APELLIDO = (By.ID, "last-name")
    INPUT_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        """Inicializa el navegador y una espera explícita de hasta 10 segundos."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos_envio(self, nombre, apellido, codigo_postal):
        """Completa el formulario del primer paso del checkout (checkout-step-one)."""
        # Esperamos explícitamente a que cargue el primer campo antes de escribir
        self.wait.until(EC.visibility_of_element_located(self.INPUT_NOMBRE)).send_keys(nombre)
        self.driver.find_element(*self.INPUT_APELLIDO).send_keys(apellido)
        self.driver.find_element(*self.INPUT_CODIGO_POSTAL).send_keys(codigo_postal)

    def hacer_click_continuar(self):
        """Envía el formulario de datos personales para avanzar al resumen de compra."""
        self.driver.find_element(*self.BOTON_CONTINUAR).click()

    def hacer_click_finalizar(self):
        """Confirma la orden en la pantalla de resumen (checkout-step-two)."""
        # Usamos element_to_be_clickable para asegurar que la transición haya terminado
        self.wait.until(EC.element_to_be_clickable(self.BOTON_FINALIZAR)).click()

    def obtener_mensaje_confirmacion(self):
        """Devuelve el título de confirmación de compra exitosa (checkout-complete)."""
        elemento = self.wait.until(EC.visibility_of_element_located(self.MENSAJE_CONFIRMACION))
        return elemento.text

    def obtener_mensaje_error(self):
        """Devuelve el texto de alerta cuando faltan campos obligatorios en el formulario."""
        elemento = self.wait.until(EC.visibility_of_element_located(self.MENSAJE_ERROR))
        return elemento.text