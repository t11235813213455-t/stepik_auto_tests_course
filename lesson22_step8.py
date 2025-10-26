from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
import os

try: 
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # вводим имя
    element1 = browser.find_element(By.CSS_SELECTOR,"[name='firstname']")
    element1.send_keys("Имя")

    # вводим фамилию
    element2 = browser.find_element(By.CSS_SELECTOR,"[name='lastname']")
    element2.send_keys("Фамилия")

    # вводим email
    element3 = browser.find_element(By.CSS_SELECTOR,"[name='email']")
    element3.send_keys("e@mail")

    #загружаем файл
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_name = "Text.txt"
    file_path = os.path.join(current_dir, file_name)
    element = browser.find_element(By.CSS_SELECTOR, "[type='file']")
    element.send_keys(file_path)

    # нажимаем на кнопку submit
    submit = browser.find_element(By.CSS_SELECTOR, ".btn")
    submit.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()