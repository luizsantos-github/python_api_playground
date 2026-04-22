import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
apiKey = os.getenv('API_KEY')

base_url = 'https://newsapi.org/v2/top-headlines'
params = {
    'country': 'us',
    'apiKey': apiKey
}

newsResponse = requests.get(base_url, params=params)

# Structure
print(json.dumps(newsResponse.json(), indent=4))

articles = newsResponse.json()['articles']
for article in articles:
   print(article['title'])