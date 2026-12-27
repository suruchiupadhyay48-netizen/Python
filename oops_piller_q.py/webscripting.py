

import requests 
from bs4 import BeautifulSoup

url = "https://www.flipkart.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
title = soup.title.text
print(title)


