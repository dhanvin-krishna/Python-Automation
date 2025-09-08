from bs4 import BeautifulSoup as bs
import  requests

url = "https://www.scrapethissite.com/pages/simple/"
page = requests.get(url)
print(page.status_code)
soup = bs(page.text, 'html.parser')
print("test")
print(soup.prettify())
