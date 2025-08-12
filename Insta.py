from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import requests
import time

driver=webdriver.WebDriver()
driver.get("https://in.linkedin.com/")
time.sleep(3)
button=driver.find_element(By.CLASS_NAME,"nsm7Bb-HzV7m-LgbsSe-bN97Pc-sM5MNb oXtfBe-l4eHX")
time.sleep(2)
button.click()
inputs=driver.find_elements(By.TAG_NAME,"input")
print(inputs)
email=inputs[0].send_keys("abhikollepara333@gmail.com")
time.sleep(2)
button=driver.find_element(By.CLASS_NAME,"VfPpkd-LgbsSe VfPpkd-LgbsSe-OWXEXe-k8QpJ VfPpkd-LgbsSe-OWXEXe-dgl2Hf nCP5yc AjY5Oe DuMIQc LQeN7 BqKGqe Jskylb TrZEUc lw1w4b")
time.sleep(2)
button.click()

