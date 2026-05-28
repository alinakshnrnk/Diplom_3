import allure
from pages.base_page import BasePage
from locators.locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    PATH = "/feed"

    def open(self):
        super().open(self.PATH)

    @allure.step("Проверка: открыта страница ленты заказов")
    def is_opened(self):
        return self.is_visible(OrderFeedPageLocators.PAGE_HEADING)

    @allure.step("Клик по первому заказу в ленте")
    def click_first_order(self):
        self.click(OrderFeedPageLocators.FIRST_ORDER_CARD)

    @allure.step("Проверка: модальное окно деталей заказа открыто")
    def is_order_detail_modal_open(self):
        return self.is_visible(OrderFeedPageLocators.ORDER_DETAIL_NUMBER)

    @allure.step("Получить значение счётчика 'Выполнено за все время'")
    def get_total_done_count(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_DONE_COUNTER))

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_today_done_count(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_DONE_COUNTER))

    @allure.step("Получить список номеров заказов в разделе 'В работе'")
    def get_in_progress_order_numbers(self):
        try:
            elements = self.find_all(OrderFeedPageLocators.IN_PROGRESS_ORDER_NUMBERS)
            return [el.text.strip() for el in elements if el.text.strip()]
        except Exception:
            return []

    @allure.step("Получить все номера заказов из ленты")
    def get_all_order_numbers_in_feed(self):
        from locators.locators import OrderHistoryPageLocators
        elements = self.find_all(OrderHistoryPageLocators.ORDER_NUMBERS)
        return [el.text.strip() for el in elements]
