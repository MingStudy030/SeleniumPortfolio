from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from base.BasePage import BasePage
import config.config as config
import pages.PageElements as pe
import time
import base64

# 창 최대화 하기
options = Options()
options.add_argument("--start-maximized")

# chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=options)
BasePage = BasePage(driver)

# 패션고 페이지로 이동하기
driver.get(config.BASE_URL)

# 웹 페이지가 로드될 때까지 기다리기
# driver.implicitly_wait(5)

# 쿠키 버튼 클릭
BasePage.click_element(pe.cookie_button)

# 첫 번째 팝업 종료하기
BasePage.click_element(pe.first_close_modal)

# 로그인 페이지 진입하기
BasePage.click_element(pe.sign_in_button)

# Password 암호화 하기
decoded_password = base64.b64decode(config.PASSWORD).decode('utf-8')

# ID / Password / 로그인 버튼 클릭하기
BasePage.input_element(pe.email_input_field, config.EMAIL)
BasePage.input_element(pe.password_input_field, decoded_password)
BasePage.click_element(pe.login_button)

# 패션고 메인 로고 클릭하기
BasePage.is_displayed(pe.ds_main_logo)
BasePage.click_element(pe.find_product_menu)