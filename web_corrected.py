from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

def scrape_sun_sport():
    web = 'https://www.thesun.co.uk/sport/'
    
    # Use the correct chromedriver path
    services = Service("/usr/local/Caskroom/chromedriver/139.0.7258.68/chromedriver-mac-x64/chromedriver")
    driver = webdriver.Chrome(service=services)
    
    try:
        print("Loading website...")
        driver.get(web)
        
        # Wait for page to load
        print("Waiting for page to load...")
        time.sleep(5)
        
        # Find containers with the correct class
        print("Finding news containers...")
        containers = driver.find_elements(By.XPATH, '//div[@class="teaser__copy-container"]')
        print(f"Found {len(containers)} news containers")
        
        if not containers:
            print("No containers found. The website structure may have changed.")
            return
        
        titles = []
        subtitles = []
        links = []
        
        print("Extracting data from containers...")
        for i, container in enumerate(containers):
            try:
                # Extract headline (h3 with class teaser__subdeck)
                headline = container.find_element(By.XPATH, './/h3[@class="teaser__subdeck"]').text.strip()
                
                # Extract subtitle (p with class teaser__lead)
                subtitle = container.find_element(By.XPATH, './/p[@class="teaser__lead"]').text.strip()
                
                # Extract link
                link = container.find_element(By.XPATH, './/a').get_attribute('href')
                
                titles.append(headline)
                subtitles.append(subtitle)
                links.append(link)
                
                print(f"Extracted {i+1}: {headline[:50]}...")
                
            except Exception as e:
                print(f"Error extracting data from container {i+1}: {e}")
                continue
        
        print(f"\nSuccessfully extracted data from {len(titles)} articles")
        
        # Create DataFrame and save
        if titles:
            data = {
                'title': titles,
                'subtitle': subtitles, 
                'link': links
            }
            
            df_head = pd.DataFrame(data)
            
            # Save to CSV
            csv_filename = 'headline.csv'
            df_head.to_csv(csv_filename, index=False, encoding='utf-8')
            print(f"Data saved to {csv_filename}")
            
            # Save to Excel
            excel_filename = 'headline.xlsx'
            df_head.to_excel(excel_filename, index=False)
            print(f"Data saved to {excel_filename}")
            
            # Display first few rows
            print("\nFirst 5 articles:")
            print(df_head.head())
            
        else:
            print("No data was extracted successfully")
            
    except Exception as e:
        print(f"An error occurred: {e}")
        
    finally:
        print("Closing browser...")
        driver.quit()

if __name__ == "__main__":
    scrape_sun_sport()
