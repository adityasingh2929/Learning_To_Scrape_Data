import requests

# Important requests module info:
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
