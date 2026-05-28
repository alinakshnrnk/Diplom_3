import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import (
    ConstructorPageLocators,
    IngredientModalLocators,
    OrderConfirmationModalLocators,
)

_DND_JS = """
function simulateDragDrop(src, dst) {
    var dt = new DataTransfer();
    src.dispatchEvent(new DragEvent('dragstart', {bubbles:true, cancelable:true, dataTransfer:dt}));
    dst.dispatchEvent(new DragEvent('dragenter', {bubbles:true, cancelable:true, dataTransfer:dt}));
    dst.dispatchEvent(new DragEvent('dragover',  {bubbles:true, cancelable:true, dataTransfer:dt}));
    dst.dispatchEvent(new DragEvent('drop',      {bubbles:true, cancelable:true, dataTransfer:dt}));
    src.dispatchEvent(new DragEvent('dragend',   {bubbles:true, cancelable:true, dataTransfer:dt}));
}
simulateDragDrop(arguments[0], arguments[1]);
"""


class ConstructorPage(BasePage):
    PATH = "/"

    def open(self):
        super().open(self.PATH)

    @allure.step("Проверка: открыта страница конструктора")
    def is_opened(self):
        return self.is_visible(ConstructorPageLocators.PAGE_HEADING)

    @allure.step("Клик по первому ингредиенту")
    def click_first_ingredient(self):
        self.click(ConstructorPageLocators.FIRST_INGREDIENT)

    @allure.step("Проверка: модальное окно ингредиента открыто")
    def is_ingredient_modal_open(self):
        return self.is_visible(IngredientModalLocators.MODAL_HEADING)

    @allure.step("Закрытие модального окна ингредиента")
    def close_ingredient_modal(self):
        self.click(IngredientModalLocators.MODAL_CLOSE_BUTTON)
        self._wait_overlay_gone(timeout=10)

    @allure.step("Проверка: модальное окно ингредиента закрыто")
    def is_ingredient_modal_closed(self):
        return not self.is_visible(IngredientModalLocators.MODAL_HEADING, timeout=5)

    @allure.step("Получить значение каунтера первого ингредиента")
    def get_first_ingredient_counter(self):
        try:
            el = self.find(ConstructorPageLocators.INGREDIENT_COUNTER)
            text = el.text.strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    @allure.step("Перетащить первый ингредиент в конструктор")
    def drag_first_ingredient_to_constructor(self):
        ingredient = self.find_clickable(ConstructorPageLocators.FIRST_INGREDIENT)
        drop_zone = self.find(ConstructorPageLocators.CONSTRUCTOR_DROP_ZONE)
        counter_before = self.get_first_ingredient_counter()
        ActionChains(self.driver).drag_and_drop(ingredient, drop_zone).perform()
        if self.get_first_ingredient_counter() == counter_before:
            ingredient = self.find(ConstructorPageLocators.FIRST_INGREDIENT)
            drop_zone = self.find(ConstructorPageLocators.CONSTRUCTOR_DROP_ZONE)
            self.driver.execute_script(_DND_JS, ingredient, drop_zone)

    @allure.step("Клик по кнопке 'Оформить заказ'")
    def click_place_order(self):
        self.click(ConstructorPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Закрыть модальное окно подтверждения заказа")
    def close_order_modal(self):
        self.click(OrderConfirmationModalLocators.MODAL_CLOSE_BUTTON)
        self._wait_overlay_gone(timeout=10)

    @allure.step("Получить номер оформленного заказа из модального окна")
    def get_order_number_from_modal(self):
        self.find_visible(OrderConfirmationModalLocators.ORDER_NUMBER)
        WebDriverWait(self.driver, 60).until(
            lambda d: (
                d.find_element(*OrderConfirmationModalLocators.ORDER_NUMBER).text.strip().isdigit()
                and d.find_element(*OrderConfirmationModalLocators.ORDER_NUMBER).text.strip() != "9999"
            )
        )
        return self.find_visible(OrderConfirmationModalLocators.ORDER_NUMBER).text.strip()
