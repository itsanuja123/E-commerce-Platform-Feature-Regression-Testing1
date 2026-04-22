from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open("https://example.com/login")
    login.login("admin", "admin123")
    assert "dashboard" in driver.current_url

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open("https://example.com/login")
    login.login("wrong", "wrong")
    assert "error" in driver.page_source
