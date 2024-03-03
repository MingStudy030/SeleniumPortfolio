# selenium : 웹 자동 컨트롤을 위한 프레임워크 (가장 대중적임)
# appium : 앱 자동 컨트롤을 위한 프레임워크 (가장 대중적임)
# behave : 테스트 스텝을 정의할 수 있는 프레임워크

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from base.BasePage import BasePage
import config.config as config
import pages.PageElements as pe
import time
import base64

options = Options()
options.add_argument("--start-maximized")  # 창 최대화

# chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=options)
BasePage = BasePage(driver)

# 패션고 페이지로 이동
driver.get(config.BASE_URL)

# 웹 페이지가 로드될 때까지 기다리는 것이 좋습니다.
# driver.implicitly_wait(5)

# 쿠키 버튼 클릭
BasePage.click_element(pe.cookie_button)

# 컬렉션 뱃지 닫기
BasePage.click_element(pe.first_close_modal)

BasePage.click_element(pe.sign_in_button)

decoded_password = base64.b64decode(config.PASSWORD).decode('utf-8')

BasePage.input_element(pe.email_input_field, config.EMAIL)
BasePage.input_element(pe.password_input_field, decoded_password)
BasePage.click_element(pe.login_button)

BasePage.is_displayed(pe.ds_main_logo)
BasePage.click_element(pe.find_product_menu)