from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options 
import pandas as pd
from selenium.webdriver.common.by import By

web = 'https://www.thesun.co.uk/sport/'
path = '/usr/local/bin/chromedriver '

options = Options()
options.add_argument("--headless=new")
services = service = Service("/usr/local/Caskroom/chromedriver/139.0.7258.68/chromedriver-mac-x64/chromedriver")
driver = webdriver.Chrome(service=services, options=options)
driver.get("https://www.google.com")
driver.get(web)


containers = driver.find_elements(by="xpath",value='//div[@class="teaser__copy-container"]')
titles = []
sub = []
links = []
print(f"Found {len(containers)} news containers")
        
if not containers:
    print("No containers found. The website structure may have changed.")
    


for i,container in enumerate(containers):
    try:
        # Extract headline (h3 with class teaser__subdeck)
        headline = container.find_element(By.XPATH, './/h3[@class="teaser__subdeck"]').text.strip()
                
        # Extract subtitle (p with class teaser__lead)
        #subtitle = container.find_element(By.XPATH, './/p[@class="teaser__lead"]').text.strip()
                
        # Extract link
        link = container.find_element(By.XPATH, './/a').get_attribute('href')
                
        titles.append(headline)
        #sub.append(subtitle)
        links.append(link)
                
        print(f"Extracted {i+1}: {headline[:50]}...")
                
    except Exception as e:
        print(f"Error extracting data from container {i+1}: {e}")
        continue
        
print(f"\nSuccessfully extracted data from {len(titles)} articles")
        

data = {'title':titles,'link': links}
df_head = pd.DataFrame(data)
df_head.to_csv('headline2.csv')
df_head.to_excel('headline2.xlsx')

driver.quit()

    






