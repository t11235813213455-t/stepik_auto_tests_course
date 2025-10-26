from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
from selenium.webdriver.support.ui import Select

try: 
    link = "https://suninjuly.github.io/selects2.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # считываем значение первой переменной
    element1 = browser.find_element(By.CSS_SELECTOR, "#num1")
    x = element1.text
    element_sign = browser.find_element(By.CSS_SELECTOR, ".container .nowrap:nth-child(3)")
    sign = element_sign.text
    element2 = browser.find_element(By.CSS_SELECTOR, "#num2")
    y = element2.text

    answer = int(x) + int(y)

    # выбираем ответ
    select = Select(browser.find_element(By.CSS_SELECTOR, "#dropdown"))
    select.select_by_value(str(answer)) # ищем элемент с answer

    # Отправляем заполненную форму
    button = browser.find_element(By.CSS_SELECTOR, ".btn")
    button.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()