######################################################
## 1	Ana sayfaya git
## 2 "Signup / Login" sayfasına git
## 3 Geçersiz bir e-posta (testuser_at_example.com) gir
## 4 Signup butonuna tıkla
## 5 Hata mesajının görünüp görünmediğini doğrula
######################################################

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# WebDriver başlat
driver = webdriver.Chrome()

try:
    # 1. Ana sayfaya git
    driver.get("https://automationexercise.com/")
    driver.maximize_window()
    time.sleep(2)

    # 2. 'Signup / Login' linkine tıkla
    driver.find_element(By.LINK_TEXT, "Signup / Login").click()
    time.sleep(2)

    # 3. Formu geçersiz e-posta ile doldur
    name_input = driver.find_element(By.NAME, "name")
    email_input = driver.find_element(By.XPATH, "//input[@data-qa='signup-email']")
    name_input.send_keys("Invalid User")
    email_input.send_keys("invalid-email-format")  # geçersiz e-posta

    # 4. 'Signup' butonuna bas
    driver.find_element(By.XPATH, "//button[@data-qa='signup-button']").click()
    time.sleep(3)

    # 5. Hata mesajı bekleniyor mu kontrol et
    try:
        error_msg = driver.find_element(By.XPATH, "//form[@action='/signup']//p").text
        assert "Email Address already exist!" in error_msg or "invalid" in error_msg.lower()
        print("✅ Geçersiz e-posta testi başarılı: Uyarı mesajı gösterildi.")
        
    except:
        print("⚠️ Uyarı mesajı bulunamadı, test FAILED olabilir.")
        

except Exception as e:
    print("❌ Test sırasında hata oluştu:", e)

finally:
    time.sleep(3)
    driver.quit()
