import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
#time.sleep(10)
driver.get("https://www.myntra.com/")
driver.maximize_window()
time.sleep(2)
#driver.minimize_window()

#time.sleep(2)
driver.fullscreen_window()
time.sleep(2)
driver.back()
time.sleep(2)
print(driver.title)
print(driver.name)
print(driver.current_url)
driver.close()
















































