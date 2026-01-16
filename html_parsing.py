# Beautiful soup methods: 1. find()  =    finds the first matching elements tag         2. find_all()  = finds all matching element tags            3. select()              4. select_one()     = 3&4 selects elements using css selectors.

# h3s = soup.find_all("h3")

# for h3 in h3s:
#     pass
#     # print(h3.find("a")['title'], )
    
# print()
# print()

# price_div = soup.select(".product_price")

# for price in price_div:
#     price_pre = price.find("p").text
#     price = price_pre.split("Â")[1]
#     # print(price)


from bs4 import BeautifulSoup
import pandas as pd
import os
import joblib

# Scraping for 1 page

htmls = os.listdir("htmls")
print(htmls)

items = []
for html in htmls:
    with open(f"htmls/{html}", encoding="utf-8") as f:
        content = f.read()

    soup = BeautifulSoup(content,"html.parser")



    articles = soup.select(".product_pod")

    
    for article in articles:
        title = article.find('h3').find('a')['title']
        price_pre = article.select_one('.product_price').find('p').text
        price = float(price_pre.replace("£","").replace("Â",""))
        items.append([title,price])


df = pd.DataFrame(items,columns=["Book","Price"])
print(f"{df}\n")
# joblib.dump(df,"data.joblib")
# or we can create a csv file.
df.to_csv("data.csv",index=False)

print("\nDone.")