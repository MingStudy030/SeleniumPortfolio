import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *

waitTime = 10
BASE_DIR = os.getcwd()

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    # 윈도우 창 최대화 하는 메서드
    def maximize_window(self):
        self.driver.maximize_window()

    # 요소에 상호작용할 때, 빨간색 하이라이트 주는 메서드
    def highlight(self, element, effect_time, color, border):
        driver = element._parent

        def apply_style(s):
            driver.implicitly_wait(waitTime)
            driver.execute_script("arguments[0].setAttribute('style', arguments[1]);", element, s)

        original_style = element.get_attribute('style')
        apply_style(f"border: {border}px solid {color};")
        time.sleep(effect_time)
        apply_style(original_style)

    # 요소가 화면에 표시되었는 지 확인하는 메서드
    def is_displayed(self, locator):
        self.driver.implicitly_wait(waitTime)
        try:
            element = self.driver.find_element(by=By.XPATH, value=locator)
            self.highlight(element, 0.1, "#FF0000", 5)
            element.is_displayed()
            return True
        except Exception as e:
            print(e)
            return False
        
    # 요소를 클릭하는 메서드
    def click_element(self, locator):
        self.driver.implicitly_wait(waitTime)d
        try:
            element = self.driver.find_element(by=By.XPATH, value=locator)
            self.highlight(element, 0.1, "#FF0000", 5)
            element.click()
            return True
        except Exception as e:
            print(e)
            return False
        
    # 요소에 텍스트를 입력하는 메서드
    def input_element(self, locator, text):
        self.driver.implicitly_wait(waitTime)
        try:
            element = self.driver.find_element(by=By.XPATH, value=locator)
            self.highlight(element, 0.1, "#FF0000", 5)
            element.send_keys(text)
            return True
        except Exception as e:
            print(e)
            return False

    def assert_text(expected, result):
        """
        result 와 expected 가 같은지 비교
        :param expected: 예상결과
        :param result:  실제값
        :return:
        """
        assert result == expected, "예상 텍스트(Expected) : " + expected + "\n 실제 텍스트(result) : " + result

    # 요소가 화면에 나타날 때까지 지정한 시간만큼 대기하는 함수
    def web_driver_wait(self, by_selector, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((by_selector, locator))
            )
        except TimeoutException:
            print(f"{locator} is not found")