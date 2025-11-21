from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import requests
import re
import chromedriver_autoinstaller
chromedriver_autoinstaller.install()  


def start_inactivate_channels(driver):
    elements = driver.find_elements(By.XPATH, "//*[contains(@onclick, 'DoAction')]")

    urls = []
    for el in elements:
        onclick_value = el.get_attribute("onclick")
        if onclick_value:
            # extract URL inside DoAction('...')
            match = re.search(r"DoAction\('([^']+)'\)", onclick_value)
            if match:
                url = match.group(1)
                urls.append(url) 
    print(f"Found {len(urls)} URLs:")
    for url in urls:
        try:
            response = requests.get(url)
            print(f"✅ {url} -> {response.status_code}")
        except Exception as e:
            print(f"❌ {url} -> Error: {e}")                   
# Optional: set Chrome options
def main_function():
    chrome_options = Options()

    # Create driver
    chrome_options.add_argument("--headless=new")  # New headless mode
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    driver = webdriver.Chrome(options=chrome_options)
    
    driver.set_page_load_timeout(20)  # Stop trying after 10 seconds

    # Open Google
    try:
        driver.get("http://193.37.41.17:8080/")
    except Exception as e:
        driver.execute_script("window.stop();")

    driver.find_element(By.CSS_SELECTOR,'[name="username"]').send_keys("admin")    
    sleep(1)
    driver.find_element(By.CSS_SELECTOR,'[name="password"]').send_keys("conversormov")
    sleep(1)
    try:
        driver.find_element(By.CSS_SELECTOR,'[name="login"]').click()
    except:
        driver.execute_script("window.stop();")
    sleep(2)
    print("Logged in successfully")

     # Disable 'Show Only OFF' if enabled

    try:
        driver.execute_script('showOnlyOFF();')
    except:
        driver.execute_script("window.stop();")
        driver.execute_script('showOnlyOFF();')
    print("Show Only OFF disabled")    

    sleep(2)
    while True: 

        try:
            start_inactivate_channels(driver)
        except:
            driver.execute_script("window.stop();")
            start_inactivate_channels(driver)
        try:
            driver.refresh()
            sleep(5)
        except:
            driver.execute_script("window.stop();")   
            if (driver.current_url!="http://193.37.41.17:8080/dashboard.php"):
                    driver.quit()   
                    print("Session expired. Exiting...")
                    break
    main_function()                

if __name__ == "__main__":
    main_function()