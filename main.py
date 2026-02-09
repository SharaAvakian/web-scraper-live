import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com/news")

soup = BeautifulSoup(response.text, "html.parser")


list_of_articles =[span.find("a").text for span in soup.find_all("span",class_ = "titleline")if span.find("a").text]
print(list_of_articles)
list_of_article_href = [span.find("a").get("href") for span in soup.find_all("span",class_ = "titleline")]
print(list_of_article_href)
list_of_articles_upvotes = [int(score.getText().split()[0]) for score in soup.find_all("span",class_ = "score")]
print(list_of_articles_upvotes)


largest = max(list_of_articles_upvotes)
largest_index = list_of_articles_upvotes.index(largest)
print(list_of_articles[largest_index])
print(list_of_article_href[largest_index])