import allure
from pages.header import Header
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage


@allure.feature("Основной функционал конструктора")
class TestConstructor:

    @allure.title("Переход на страницу конструктора по клику в шапке")
    def test_navigate_to_constructor_via_header(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open()

        header = Header(driver)
        header.click_constructor()

        constructor_page = ConstructorPage(driver)
        assert constructor_page.is_opened(), (
            "Конструктор не открылся после клика по ссылке в шапке"
        )

    @allure.title("Переход на страницу ленты заказов по клику в шапке")
    def test_navigate_to_order_feed_via_header(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open()

        header = Header(driver)
        header.click_order_feed()

        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.is_opened(), (
            "Лента заказов не открылась после клика по ссылке в шапке"
        )

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_click_ingredient_opens_modal(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open()
        constructor_page.click_first_ingredient()

        assert constructor_page.is_ingredient_modal_open(), (
            "Модальное окно с деталями ингредиента не появилось после клика"
        )

    @allure.title("Модальное окно ингредиента закрывается кликом по крестику")
    def test_close_ingredient_modal_with_cross(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open()
        constructor_page.click_first_ingredient()
        constructor_page.close_ingredient_modal()

        assert constructor_page.is_ingredient_modal_closed(), (
            "Модальное окно не закрылось после клика по крестику"
        )

    @allure.title("При добавлении ингредиента в заказ каунтер увеличивается")
    def test_ingredient_counter_increases_on_drag(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open()

        counter_before = constructor_page.get_first_ingredient_counter()
        constructor_page.drag_first_ingredient_to_constructor()
        counter_after = constructor_page.get_first_ingredient_counter()

        assert counter_after > counter_before, (
            f"Каунтер ингредиента не увеличился: было {counter_before}, стало {counter_after}"
        )

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_place_order(self, logged_in_driver):
        constructor_page = ConstructorPage(logged_in_driver)
        constructor_page.open()
        constructor_page.drag_first_ingredient_to_constructor()
        constructor_page.click_place_order()

        order_number = constructor_page.get_order_number_from_modal()
        assert order_number.isdigit(), (
            f"После оформления заказа не отображается номер заказа, получено: '{order_number}'"
        )
