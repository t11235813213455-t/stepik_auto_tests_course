from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "http://suninjuly.github.io/explicit_wait2.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # ожидаем, пока цена станет 100$
    price = WebDriverWait(browser, 12).until(
    	EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#price"), "$100"))
    
    # нажимаем кнопку book
    book = browser.find_element(By.CSS_SELECTOR, "#book")
    book.click()

	# считываем значение переменной х
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    y = calc(int(x_element.text))

    # вводим ответ
    element = browser.find_element(By.CSS_SELECTOR, "#answer")
    element.send_keys(y)

    # нажимаем на кнопку submit
    submit = browser.find_element(By.CSS_SELECTOR, "#solve")
    submit.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()