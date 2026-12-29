from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.itvedant.com/")

print(driver.title)

driver.quit()
