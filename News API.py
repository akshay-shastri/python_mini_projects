import requests 
import json 
 
query = input("What type of news are you interested in? ") 
 
# Use only recent news (remove the old 'from' date) 
url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&language=en&apiKey=dbe57b028aeb41e285a226a94865f7a7" 
 
r = requests.get(url) 
 
# Convert response to JSON 
news = r.json() 
 
# Check if response was successful 
if news.get("status") != "ok": 
    print("No news found or an error occurred:", news) 
else: 
    # Print articles 
    for article in news["articles"]: 
        print(article["title"]) 
        print(article["description"]) 
        print("--------------------------------------") 