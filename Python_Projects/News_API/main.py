import requests

topic = input("What types of news so you want to read today ?")
api = "5ad4b5fb068b44eeb2464a211e7723c6"
url = f"https://newsapi.org/v2/everything?q={topic}&from=2025-08-19&sortBy=publishedAt&apiKey={api}"
print(url)

r = requests.get(url) 

data = r.json()
articles = data["articles"]

for article in articles:
    print(article['title'], article['url'])
    print("\n-------------------------------------------------------------------\n")
