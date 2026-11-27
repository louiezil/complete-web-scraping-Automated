from bs4 import BeautifulSoup
import requests
import logging


def scrapping():
    # lets scrap Ebay now
    try:
        url = "https://www.furbify.de/alle-notebooks?filter=7384426:Dell"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=60)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            products_pod = soup.find_all(class_="product__data")

            dictionary = {}
            for each in products_pod:
                laptop_name = each.find("h2", class_="product__name").find("a")
                info = each.find(class_="product__params-inner").find_all(
                    class_="product__param-value col-6"
                )
                p = info[0].text
                m = info[1].text
                s = info[2].text

                price = each.find(
                    "span",
                    class_="price-gross-format",
                ).find("span")
                dictionary[laptop_name.text.strip()] = {
                    "processor": p.strip(),
                    "memory": m.strip(),
                    "storage": s.strip(),
                    "price": price.text,
                }
            if dictionary:
                return dictionary
            return None
    except Exception as e:
        logging.error(f"error with scrapping:{e}")
        return None
