from bs4 import BeautifulSoup as bs
import  requests

url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue'
headers = {'user-agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3 ('email': 'dhanvinkrishna2007@gmail.com') requests"}

page = requests.get(url,headers=headers)
soup = bs(page.text, 'html.parser')
table = soup.find_all('table')[1]
print(table) 