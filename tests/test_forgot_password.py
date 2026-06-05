import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage


@allure.feature("Восстановление пароля")
class TestForgotPassword:

    @allure.title("Переход на страницу восстановления пароля по кнопке 'Восстановить пароль'")
    def test_navigate_to_forgot_password_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_forgot_password()

        forgot_page = ForgotPasswordPage(driver)
        assert forgot_page.is_opened(), (
            "Страница восстановления пароля не открылась после клика по ссылке"
        )

    @allure.title("Ввод email и клик по кнопке 'Восстановить' ведёт на страницу сброса пароля")
    def test_submit_email_redirects_to_reset_page(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.enter_email("test@example.com")
        forgot_page.click_restore_button()
        forgot_page.wait_for_reset_page()

        assert "/reset-password" in driver.current_url, (
            "После отправки email не произошёл редирект на страницу сброса пароля"
        )

    @allure.title("Клик по иконке показать/скрыть пароль делает поле активным")
    def test_show_hide_password_activates_field(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.enter_email("test@example.com")
        forgot_page.click_restore_button()
        forgot_page.wait_for_reset_page()

        forgot_page.click_show_hide_password()

        assert forgot_page.is_password_field_active(), (
            "После клика на иконку показать/скрыть пароль поле не стало активным (не подсвечено)"
        )
