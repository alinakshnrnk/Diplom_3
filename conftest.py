import pytest
import random
import string
import requests
from selenium import webdriver

from helpers.config import BASE_URL, API_URL
from pages.login_page import LoginPage


def _random_string(length=8):
    return "".join(random.choices(string.ascii_lowercase, k=length))


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome or firefox",
    )


@pytest.fixture(scope="session")
def browser_name(request):
    return request.config.getoption("--browser")


@pytest.fixture
def driver(browser_name):
    if browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        options.set_preference("browser.privatebrowsing.autostart", True)
        drv = webdriver.Firefox(options=options)
    else:
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--incognito")
        drv = webdriver.Chrome(options=options)

    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def registered_user():
    user = {
        "email": f"{_random_string()}@test.com",
        "password": _random_string(10),
        "name": _random_string(),
    }
    response = requests.post(f"{API_URL}/auth/register", json=user)
    if response.status_code != 200:
        pytest.fail(f"Не удалось создать пользователя: {response.text}")
    data = response.json()
    user["access_token"] = data["accessToken"]
    user["refresh_token"] = data["refreshToken"]

    yield user

    try:
        requests.delete(
            f"{API_URL}/auth/user",
            headers={"Authorization": user["access_token"]},
            timeout=10,
        )
    except Exception:
        pass


@pytest.fixture
def logged_in_driver(driver, registered_user):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(registered_user["email"], registered_user["password"])

    token = driver.execute_script("return localStorage.getItem('accessToken');")
    if not token:
        pytest.fail(f"Токен не найден после входа. Текущий URL: {driver.current_url}")

    return driver
