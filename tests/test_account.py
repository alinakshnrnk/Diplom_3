import allure
from pages.account_page import AccountPage


@allure.feature("Личный кабинет")
class TestAccount:

    @allure.title("Переход в личный кабинет по клику в шапке")
    def test_navigate_to_account_via_header(self, logged_in_driver):
        account_page = AccountPage(logged_in_driver)
        account_page.open()

        assert account_page.is_opened(), (
            "Личный кабинет не открылся после клика по ссылке в шапке"
        )

    @allure.title("Переход в раздел 'История заказов'")
    def test_navigate_to_order_history(self, logged_in_driver):
        account_page = AccountPage(logged_in_driver)
        account_page.open()
        account_page.click_order_history()

        assert "/account/order-history" in logged_in_driver.current_url, (
            "Страница истории заказов не открылась"
        )

    @allure.title("Выход из аккаунта перенаправляет на страницу входа")
    def test_logout_redirects_to_login_page(self, logged_in_driver):
        account_page = AccountPage(logged_in_driver)
        account_page.open()
        account_page.click_logout()

        assert account_page.is_login_page_shown(), (
            "После выхода из аккаунта не отображается страница входа"
        )
