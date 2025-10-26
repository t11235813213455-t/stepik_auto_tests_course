from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "http://suninjuly.github.io/redirect_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # нажимаем на кнопку
    submit = browser.find_element(By.CSS_SELECTOR, ".btn")
    submit.click()

    # переключаемся на новую вкладку
    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

	# считываем значение переменной х
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    y = calc(int(x_element.text))

    # вводим ответ
    element = browser.find_element(By.CSS_SELECTOR, "#answer")
    element.send_keys(y)

    # нажимаем на кнопку submit
    submit = browser.find_element(By.CSS_SELECTOR, ".btn")
    submit.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()