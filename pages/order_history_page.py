import allure
from pages.base_page import BasePage
from locators.locators import OrderHistoryPageLocators


class OrderHistoryPage(BasePage):
    PATH = "/account/order-history"

    def open(self):
        super().open(self.PATH)

    @allure.step("Получить все номера заказов из истории заказов")
    def get_order_numbers(self):
        elements = self.find_all(OrderHistoryPageLocators.ORDER_NUMBERS)
        return [el.text.strip() for el in elements]
