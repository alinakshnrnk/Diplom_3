import allure
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from pages.order_history_page import OrderHistoryPage
from pages.account_page import AccountPage
from pages.header import Header


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик по заказу в ленте открывает модальное окно с деталями")
    def test_click_order_opens_detail_modal(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open()
        order_feed_page.click_first_order()

        assert order_feed_page.is_order_detail_modal_open(), (
            "Модальное окно деталей заказа не появилось после клика по заказу"
        )

    @allure.title("Заказы пользователя из истории заказов отображаются в ленте заказов")
    def test_user_orders_appear_in_feed(self, logged_in_driver):
        constructor_page = ConstructorPage(logged_in_driver)
        constructor_page.open()
        constructor_page.drag_first_ingredient_to_constructor()
        constructor_page.click_place_order()
        constructor_page.get_order_number_from_modal()
        constructor_page.close_order_modal()

        header = Header(logged_in_driver)
        header.click_personal_account()

        account_page = AccountPage(logged_in_driver)
        account_page.click_order_history()

        history_page = OrderHistoryPage(logged_in_driver)
        history_order_numbers = history_page.get_order_numbers()

        header.click_order_feed()
        order_feed_page = OrderFeedPage(logged_in_driver)
        feed_order_numbers = order_feed_page.get_all_order_numbers_in_feed()

        history_set = {int(n.lstrip("#")) for n in history_order_numbers if n.lstrip("#").isdigit()}
        feed_set = {int(n.lstrip("#")) for n in feed_order_numbers if n.lstrip("#").isdigit()}

        assert history_set & feed_set, (
            "Ни один заказ из истории пользователя не найден в ленте заказов"
        )

    @allure.title("После создания заказа счётчик 'Выполнено за все время' увеличивается")
    def test_total_done_counter_increases_after_order(self, logged_in_driver):
        order_feed_page = OrderFeedPage(logged_in_driver)
        order_feed_page.open()
        total_before = order_feed_page.get_total_done_count()

        constructor_page = ConstructorPage(logged_in_driver)
        constructor_page.open()
        constructor_page.drag_first_ingredient_to_constructor()
        constructor_page.click_place_order()
        constructor_page.get_order_number_from_modal()

        order_feed_page.open()
        total_after = order_feed_page.get_total_done_count()

        assert total_after > total_before, (
            f"Счётчик 'Выполнено за все время' не увеличился: было {total_before}, стало {total_after}"
        )

    @allure.title("После создания заказа счётчик 'Выполнено за сегодня' увеличивается")
    def test_today_done_counter_increases_after_order(self, logged_in_driver):
        order_feed_page = OrderFeedPage(logged_in_driver)
        order_feed_page.open()
        today_before = order_feed_page.get_today_done_count()

        constructor_page = ConstructorPage(logged_in_driver)
        constructor_page.open()
        constructor_page.drag_first_ingredient_to_constructor()
        constructor_page.click_place_order()
        constructor_page.get_order_number_from_modal()

        order_feed_page.open()
        today_after = order_feed_page.get_today_done_count()

        assert today_after > today_before, (
            f"Счётчик 'Выполнено за сегодня' не увеличился: было {today_before}, стало {today_after}"
        )

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_new_order_number_appears_in_progress(self, logged_in_driver):
        constructor_page = ConstructorPage(logged_in_driver)
        constructor_page.open()
        constructor_page.drag_first_ingredient_to_constructor()
        constructor_page.click_place_order()
        order_number = constructor_page.get_order_number_from_modal()

        order_feed_page = OrderFeedPage(logged_in_driver)
        order_feed_page.open()
        in_progress = order_feed_page.get_in_progress_order_numbers()

        order_num_int = int(order_number.lstrip("#"))
        in_progress_ints = [int(n) for n in in_progress if n.isdigit()]

        assert order_num_int in in_progress_ints, (
            f"Номер заказа {order_number} не найден в разделе 'В работе'. "
            f"Текущие заказы в работе: {in_progress}"
        )
