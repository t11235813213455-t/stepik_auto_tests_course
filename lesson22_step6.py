from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "https://suninjuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # считываем значение переменной х
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    y = calc(int(x_element.text))

    # вводим ответ
    element = browser.find_element(By.CSS_SELECTOR, "#answer")
    element.send_keys(y)

    # чекаем чекбокс
    checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    checkbox.click()

    # чекаем радиобокс
    radiobox = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    browser.execute_script("return arguments[0].scrollIntoView(true);", radiobox)
    radiobox.click()

    # нажимаем на кнопку submit
    submit = browser.find_element(By.CSS_SELECTOR, ".btn")
    browser.execute_script("return arguments[0].scrollIntoView(true);", submit)
    time.sleep(5)
    submit.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()