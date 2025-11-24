import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    driver_instance = webdriver.Chrome(options=options)
    yield driver_instance

    driver_instance.quit()


def test_selenium_web(driver):
    url = "https://www.selenium.dev/"
    driver.get(url)

    assert "Selenium" in driver.title
    assert driver.current_url.startswith(url)


def test_google(driver):
    url = "https://www.google.com/"
    driver.get(url)

    assert "Google" in driver.title
    assert driver.current_url.startswith(url)


def test_github(driver):
    url = "https://github.com/"
    driver.get(url)

    assert "GitHub" in driver.title
    assert driver.current_url.startswith(url)
