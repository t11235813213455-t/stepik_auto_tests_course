from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "https://suninjuly.github.io/get_attribute.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # считываем значение переменной х
    x_element = browser.find_element(By.CSS_SELECTOR, "img")
    x = x_element.get_attribute("valuex")
    y = calc(x)

    # вводим ответ
    element = browser.find_element(By.CSS_SELECTOR, "#answer")
    element.send_keys(y)

    # чекаем чекбокс
    checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    checkbox.click()

    # чекаем радиобокс
    radiobox = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    radiobox.click()

    # нажимаем на кнопку submit
    submit = browser.find_element(By.CSS_SELECTOR, ".btn")
    submit.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()