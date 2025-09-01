######################################################
## 1 Ana sayfaya git
## 2 “Products” sayfasına git
## 3 Ürünlerin listelendiğini kontrol et
## 4 İlk ürünü sepete ekle (Add to cart)
## 5 Açılan pencereden “View Cart” tıkla
## 6 Sepet sayfasında ürünün listelendiğini doğrula
######################################################

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains

# WebDriver başlat
driver = webdriver.Chrome()

try:
    # 1. Siteye git
    driver.get("https://automationexercise.com/")
    driver.maximize_window()
    time.sleep(2)

    # 2. 'Products' sayfasına tıkla
    driver.find_element(By.LINK_TEXT, "Products").click()
    time.sleep(3)

    # 3. Ürün listesi yüklendi mi kontrol et
    product_list = driver.find_elements(By.CLASS_NAME, "product-image-wrapper")
    assert len(product_list) > 0, "Ürün listesi boş"
    print(f"🛍️ {len(product_list)} ürün bulundu.")

    # 4. İlk ürüne hover yap ve sepete ekle butonuna tıkla
    first_product = product_list[0]
    actions = ActionChains(driver)
    actions.move_to_element(first_product).perform()
    time.sleep(1)
    first_product.find_element(By.XPATH, ".//a[contains(text(),'Add to cart')]").click()
    time.sleep(2)

    # 5. 'View Cart' butonuna tıkla
    driver.find_element(By.XPATH, "//u[contains(text(),'View Cart')]").click()
    time.sleep(3)

    # 6. Sepette ürün var mı kontrol et
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_description")
    assert len(cart_items) > 0, "Sepet boş görünüyor!"
    print("✅ Test başarılı: Ürün sepete eklendi ve doğru şekilde görüntülendi.")

except Exception as e:
    print("❌ Test başarısız:", e)

finally:
    time.sleep(5)
    driver.quit()
