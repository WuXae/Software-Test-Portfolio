######################################################
## 1	Ana sayfaya git
## 2 "Signup / Login" linkine tıkla
## 3 İsim ve geçerli e-posta gir
## 4 "Signup" butonuna bas
## 5 Detaylı formu doldur (isim, şifre, adres vs.)
## 6 "Create Account" butonuna bas
## 7 “Account Created” mesajını doğrula
######################################################

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import random

# Rastgele e-posta üretici
def generate_email():
    return f"testuser_{random.randint(1000,9999)}@example.com"

# WebDriver başlat
driver = webdriver.Chrome()

try:
    # 1. Siteye git
    driver.get("https://automationexercise.com/")
    driver.maximize_window()
    time.sleep(2)

    # 2. 'Signup / Login' butonuna tıkla
    driver.find_element(By.LINK_TEXT, "Signup / Login").click()
    time.sleep(2)

    # 3. İsim ve geçerli e-posta gir
    name_input = driver.find_element(By.NAME, "name")
    email_input = driver.find_element(By.XPATH, "//input[@data-qa='signup-email']")
    name_input.send_keys("Test User")
    email_input.send_keys(generate_email())
    driver.find_element(By.XPATH, "//button[@data-qa='signup-button']").click()
    time.sleep(3)

    # 4. Detaylı form alanlarını doldur
    driver.find_element(By.ID, "id_gender1").click()
    driver.find_element(By.ID, "password").send_keys("Test1234!")
    driver.find_element(By.ID, "days").send_keys("10")
    driver.find_element(By.ID, "months").send_keys("May")
    driver.find_element(By.ID, "years").send_keys("1990")
    driver.find_element(By.ID, "first_name").send_keys("Test")
    driver.find_element(By.ID, "last_name").send_keys("User")
    driver.find_element(By.ID, "address1").send_keys("123 Main Street")
    driver.find_element(By.ID, "country").send_keys("Canada")
    driver.find_element(By.ID, "state").send_keys("Ontario")
    driver.find_element(By.ID, "city").send_keys("Toronto")
    driver.find_element(By.ID, "zipcode").send_keys("M5H2N2")
    driver.find_element(By.ID, "mobile_number").send_keys("1234567890")

    # 5. 'Create Account' butonuna tıkla
    driver.find_element(By.XPATH, "//button[@data-qa='create-account']").click()
    time.sleep(3)

    # 6. 'Account Created!' mesajını kontrol et
    success_msg = driver.find_element(By.TAG_NAME, "h2").text
    assert "ACCOUNT CREATED!" in success_msg.upper()
    driver.save_screenshot()
    print("✅ Test başarılı: Hesap oluşturuldu.")



except Exception as e:
    print("❌ Test başarısız:", e)


finally:
    time.sleep(5)
    driver.quit()
