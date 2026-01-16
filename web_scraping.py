# Important requests module info:  (two types of requests when dealing with the websites (HTTP), get and post)
'''
        response property. Its used for:
            1. sending http requests 
            2. Allows us to fetch the content of the webpage (download it)
            3. Its commonly used as the first step in webscraping (i.e downloading the webpages is the first step) before parsing the HTML with BeautifulSoup.
            4. We can use Selenium for javascript work 
        
        Response properties:
            response.text = HTML content as unicode text
            response.content = Raw bytes of the response
            response.status_code = HTTP status code
            response.headers = Metadata like content-type, server info

        Status codes:
            200 = OK (Success)
            404 = Not found
            403 = Forbidden
            500 = Internal server error
'''

# We download the webpages using 'requests' module because we want to download the webpages. We do so in order to avoid hitting the server many times, or else we'll get blocked.


import requests
import os

os.mkdir("htmls")

for i in range(1,51):
    a = requests.get(f"https://books.toscrape.com/catalogue/page-{i}.html")
    with open(f"htmls/page_{i}.html", "w", encoding="utf-8") as f:
        f.write(a.text)