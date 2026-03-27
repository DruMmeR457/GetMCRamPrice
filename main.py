from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set up Selenium

driver_path = '''C:\\Users\\Grant\\.cache\\selenium\\chromedriver'''
driver = webdriver.Chrome()

driver.get('https://www.microcenter.com/product/669827/crucial-pro-64gb-(2-x-32gb)-ddr5-5600-pc5-44800-cl46-dual-channel-desktop-memory-kit-cp2k32g56c46u5-black')

# Wait for multiple elements to be present
WebDriverWait(driver, 20).until(
EC.presence_of_all_elements_located((By.ID, 'pricing'))
)

# Extract text from all elements with the specified class
elements = driver.find_elements(By.ID, 'pricing')

# Loop through each element and print the text
for element in elements:
    print("Product Price:", element.get_attribute('content'))