from venv import logger

from numpy.ma.testutils import assert_equal
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.maximize_window()
url = "https://www.baidu.com"

driver.get(url)
# driver.find_element(By.ID,"chat-textarea").send_keys("selenium")
# driver.find_element(By.XPATH,'//*[@id="chat-submit-button"]').click()

# driver.find_element(By.LINK_TEXT,"新闻").
# print(driver.current_window_handle)

assert driver.title == "百度一下，你就知" or "百度一" in driver.title
print("pass")



# driver.quit()