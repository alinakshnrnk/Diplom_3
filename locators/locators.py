from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']/..")
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']/..")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']/..")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//div[contains(@class,'Auth_login__')]//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class ForgotPasswordPageLocators:
    PAGE_HEADING = (By.XPATH, "//h2[text()='Восстановление пароля']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='name' and not(@disabled)]")
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    SHOW_HIDE_PASSWORD_BUTTON = (By.XPATH,
        "//input[@name='Введите новый пароль']"
        "/following-sibling::div[contains(@class,'input__icon-action')]"
    )
    PASSWORD_INPUT_WRAPPER = (By.XPATH,
        "//input[@name='Введите новый пароль']"
        "/parent::div[contains(@class,'input')]"
    )


class AccountPageLocators:
    PROFILE_LINK = (By.XPATH, "//a[contains(@class,'Account_link__') and @href='/account/profile']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(@class,'Account_link__') and @href='/account/order-history']")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class,'Account_button__')]")
    LOGIN_HEADING = (By.XPATH, "//h2[text()='Вход']")


class ConstructorPageLocators:
    PAGE_HEADING = (By.XPATH, "//h1[text()='Соберите бургер']")
    FIRST_INGREDIENT = (By.XPATH,
        "(//a[contains(@class,'BurgerIngredient_ingredient__')])[1]"
    )
    INGREDIENT_COUNTER = (By.XPATH,
        "(//a[contains(@class,'BurgerIngredient_ingredient__')])[1]"
        "//p[contains(@class,'counter_counter__num__')]"
    )
    CONSTRUCTOR_DROP_ZONE = (By.XPATH,
        "//span[contains(@class,'BurgerConstructor_basket__listContainer__')]"
    )
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")


class IngredientModalLocators:
    MODAL_HEADING = (By.XPATH, "//h2[contains(@class,'Modal_modal__title_modified__')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class,'Modal_modal_overlay__')]")


class OrderConfirmationModalLocators:
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'Modal_modal__title_shadow__')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")


class OrderFeedPageLocators:
    PAGE_HEADING = (By.XPATH, "//h1[text()='Лента заказов']")
    FIRST_ORDER_CARD = (By.XPATH,
        "(//a[contains(@class,'OrderHistory_link__')])[1]"
    )
    ORDER_DETAIL_NUMBER = (By.XPATH,
        "//div[contains(@class,'Modal_orderBox__')]"
        "//p[contains(@class,'text_type_digits-default')]"
    )
    TOTAL_DONE_COUNTER = (By.XPATH, "(//p[contains(@class,'OrderFeed_number__')])[1]")
    TODAY_DONE_COUNTER = (By.XPATH, "(//p[contains(@class,'OrderFeed_number__')])[2]")
    IN_PROGRESS_ORDER_NUMBERS = (By.XPATH,
        "//ul[contains(@class,'OrderFeed_orderList__')"
        " and not(contains(@class,'OrderFeed_orderListReady__'))]//li"
    )


class OrderHistoryPageLocators:
    ORDER_NUMBERS = (By.XPATH,
        "//a[contains(@class,'OrderHistory_link__')]"
        "//p[contains(@class,'text_type_digits-default')]"
    )
