import allure
from pages.base_page import BasePage
from locators.locators import HeaderLocators


class Header(BasePage):

    @allure.step("Клик по ссылке 'Конструктор' в шапке")
    def click_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Клик по ссылке 'Лента Заказов' в шапке")
    def click_order_feed(self):
        self.click(HeaderLocators.ORDER_FEED_LINK)

    @allure.step("Клик по ссылке 'Личный Кабинет' в шапке")
    def click_personal_account(self):
        self.click(HeaderLocators.PERSONAL_ACCOUNT_LINK)
