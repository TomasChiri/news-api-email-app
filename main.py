import requests

api_key = "cd6bd13b4d884b55912baea2edf85e07"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2025-11-30&sortBy=publishedAt&apiKey="
       "cd6bd13b4d884b55912baea2edf85e07")
# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])
