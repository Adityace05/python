import requests
# request.get()
# request.post()

# bs4 module
from bs4 import BrautifulSoup
url = 'httlsp://www.codewithharry.com/blogpost/django-cheatsheet/' 
r = requests.get(url)

soup = BeautifulSoup(r.text, "html.parser")

for heading in soup.find_all("h2"):
    print(heading.text)