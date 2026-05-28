import allure
from pages.base_page import BasePage
from locators.locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):
    PATH = "/forgot-password"

    def open(self):
        super().open(self.PATH)

    @allure.step("Проверка: открыта страница восстановления пароля")
    def is_opened(self):
        return self.is_visible(ForgotPasswordPageLocators.PAGE_HEADING)

    @allure.step("Ввод email для восстановления пароля")
    def enter_email(self, email):
        self.type_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Клик по кнопке 'Восстановить'")
    def click_restore_button(self):
        self.click(ForgotPasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Клик по иконке показать/скрыть пароль")
    def click_show_hide_password(self):
        self.click(ForgotPasswordPageLocators.SHOW_HIDE_PASSWORD_BUTTON)

    @allure.step("Проверка: поле пароля активно (подсвечено)")
    def is_password_field_active(self):
        wrapper = self.find(ForgotPasswordPageLocators.PASSWORD_INPUT_WRAPPER)
        classes = wrapper.get_attribute("class") or ""
        return "input_status_active" in classes

    def wait_for_reset_page(self):
        self.wait_url_contains("/reset-password")
