from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
import os
import sys

# Setup download directory
download_dir = os.path.abspath("pdfs")
os.makedirs(download_dir, exist_ok=True)

options = webdriver.ChromeOptions()
prefs = {
    "download.default_directory": download_dir,
    "plugins.always_open_pdf_externally": True  # Force PDF download instead of preview
}
options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 20)

# Load passenger data with validation
json_path = "backend/passenger_data.json"
if not os.path.isfile(json_path):
    print(f"File not found: {json_path}")
    sys.exit(1)

with open(json_path, "r") as f:
    content = f.read().strip()
    if not content:
        print(f"File is empty: {json_path}")
        sys.exit(1)
    passengers = json.loads(content)

for idx, passenger in enumerate(passengers, start=1):
    try:
        driver.get("https://thaiair.thaiairways.com/ETAXPrint/pages/passengerPages/passengerHomePage.jsp")
        time.sleep(2)
        # Only fill the Ticket Number field (assumed ID "pnrNo")
        # Fill Ticket Number
        wait.until(EC.presence_of_element_located((By.ID, "ticketNo"))).clear()
        driver.find_element(By.ID, "ticketNo").send_keys(passenger.get("Ticket Number", ""))

        # Fill First Name
        wait.until(EC.presence_of_element_located((By.ID, "firstName"))).clear()
        driver.find_element(By.ID, "firstName").send_keys(passenger.get("First Name", ""))

        # Fill Last Name
        wait.until(EC.presence_of_element_located((By.ID, "lastName"))).clear()
        driver.find_element(By.ID, "lastName").send_keys(passenger.get("Last Name", ""))

        # After filling the form fields...

        # Find all buttons and click the first one (assumed to be SEARCH)
        all_buttons = driver.find_elements(By.TAG_NAME, "button")
        if all_buttons:
            search_button = all_buttons[0]
            # Click using JS in case normal click doesn't work
            driver.execute_script("arguments[0].click();", search_button)
        else:
            print("No button elements found on the page!")

        select_all = wait.until(EC.element_to_be_clickable((By.ID, "selectAllCheckbox")))
        select_all.click()
        print("Clicked the Select All checkbox.")

        view_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "view-button")))
        view_btn.click()
        print("Clicked the View button.")

       
        # Click on the download invoice button
        download_btn = wait.until(EC.element_to_be_clickable((By.ID, "download_button")))
        download_btn.click()

        # Wait enough time for download to complete
        time.sleep(10)

        # Rename the newly downloaded PDF to passenger{idx}.pdf
        files = [os.path.join(download_dir, f) for f in os.listdir(download_dir) if f.endswith(".pdf")]
        if files:
            newest_file = max(files, key=os.path.getctime)
            new_name = os.path.join(download_dir, f"passenger{idx}.pdf")
            os.rename(newest_file, new_name)
            print(f"Passenger {idx} invoice downloaded and saved as {new_name}")
        else:
            print(f"Passenger {idx} invoice PDF not found.")

    except Exception as e:
        print(f"Error processing passenger {idx} with Ticket Number {passenger.get('Ticket Number', '')}: {e}")

driver.quit()
