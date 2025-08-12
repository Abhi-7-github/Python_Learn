from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import requests
import time

driver=webdriver.WebDriver()
driver.get("https://www.instagram.com/_backbencher_abhi_/")
time.sleep(3)
inputs=driver.find_elements(By.TAG_NAME,"input")
print(inputs)
user=inputs[0].send_keys("")
password=inputs[1].send_keys("")
button = driver.find_element(By.CSS_SELECTOR, "button[type=submit]")

time.sleep(2)
button.click()

button = driver.find_element(By.TAG_NAME, "a")

time.sleep(2)
button.click()
time.sleep(10)

imgs=driver.find_elements(By.TAG_NAME,"img")
imgs=[i.get_attribute("src") for i in imgs]
j=0
for k  in imgs:
    req=requests.get(k)
    with open(f"./image/{j}.png","wb") as file:
        file.write(req.content)
        print("image",j)
        j+=1