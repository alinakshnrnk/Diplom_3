import allure
from pages.base_page import BasePage
from helpers.config import BASE_URL
from locators.locators import AccountPageLocators, HeaderLocators


class AccountPage(BasePage):

    def open(self):
        self.navigate_to(BASE_URL)
        self.click(HeaderLocators.PERSONAL_ACCOUNT_LINK)
        self.wait_url_contains("/account")
        self._wait_overlay_gone()

    @allure.step("Проверка: открыта страница личного кабинета")
    def is_opened(self):
        return self.is_visible(AccountPageLocators.PROFILE_LINK)

    @allure.step("Клик по разделу 'История заказов'")
    def click_order_history(self):
        self.click(AccountPageLocators.ORDER_HISTORY_LINK)

    @allure.step("Клик по кнопке 'Выход'")
    def click_logout(self):
        self.click(AccountPageLocators.LOGOUT_BUTTON)
        self.wait_url_contains("/login")

    @allure.step("Проверка: открыта страница входа после выхода")
    def is_login_page_shown(self):
        return self.is_visible(AccountPageLocators.LOGIN_HEADING)
