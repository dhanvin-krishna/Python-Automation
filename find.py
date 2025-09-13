from bs4 import BeautifulSoup as bs
import  requests
import time

url = 'https://www.scrapethissite.com/pages/forms/'
start = time.time()
page = requests.get(url)
soup = bs(page.text, 'html.parser')
start = time.time()
p = soup.find('p' , class_ = 'lead').text.strip()
print("Find_all time:", time.time() - start)
print(p,)
