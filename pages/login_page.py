import allure
from pages.base_page import BasePage
from helpers.config import BASE_URL
from locators.locators import LoginPageLocators


class LoginPage(BasePage):
    PATH = "/login"

    def open(self):
        super().open(self.PATH)

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.type_text(LoginPageLocators.EMAIL_INPUT, email)
        self.type_text(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
        self.wait_url_equals(BASE_URL)

    @allure.step("Клик по ссылке 'Восстановить пароль'")
    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
