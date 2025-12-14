import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options

#Setup
service = Service(executable_path='/home/kns357/Desktop/FYS_APP/geckodriver')
options = Options()
options.add_argument("--headless")
options.set_preference("general.useragent.override", "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/117.0")
options.set_preference("privacy.resistFingerprinting", True)
options.set_preference("privacy.trackingprotection.enabled", True)

def get_lyrics(name):
    os.makedirs("lyrics", exist_ok=True)
    filename = f"lyrics/{name}.txt"
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    driver01 = webdriver.Firefox(service=service, options=options)
    wait = WebDriverWait(driver01, 5)

    try:
        #First try normal query
        query = f"{name} songtext"
        driver01.get("https://duckduckgo.com/")
        search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)

        try:
            lyrics_div = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '[aria-label="Song lyrics"]')))
            lyrics = lyrics_div.text

        except:
            #Retry with musixmatch + follow first link
            query = f'{name} "musixmatch"'
            driver01.get("https://duckduckgo.com/")
            search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            

            musixmatch_link = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "Rn_JXVtoPVAFyGkcaXyK.VkOimy54PtIClAT3GMbr")))

            #Get the href attribute of the first link found
            href = musixmatch_link.get_attribute("href")
            print("Musixmatch link:", href)
            driver01.get(href)

            wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

            try:
                lyrics_element = wait.until(EC.presence_of_element_located(
                    (By.CLASS_NAME, "r-zd98yo")))
            except:
                lyrics_element = wait.until(EC.presence_of_element_located(
                    (By.CLASS_NAME, "r-13awgt0")))

            lyrics = lyrics_element.text
            #print(lyrics)

        with open(filename, "w", encoding="utf-8") as file:
            file.write(lyrics)

        return lyrics

    finally:
        driver01.quit()
