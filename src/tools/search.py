import os
from dotenv import load_dotenv
from newsapi import NewsApiClient
import json

def fetch_news_articles(query: str):
    """
    Fetches news articles for a given query using the NewsAPI.
    Args:
        query (str): The search term for news (e.g., 'Apple' or 'AAPL stock').
    Returns:
        list: A list of dictionaries, where each dictionary represents a news article
              with 'headline' and 'link' keys. Returns an empty list on failure.
    """
    # Load the environment variables from the .env file
    load_dotenv()

    # Retrieve the API key from environment variables
    api_key = os.getenv('NEWS_API_KEY')
    if not api_key:
        print("Error: NEWS_API_KEY not found. Please set it in your .env file.")
        return []

    # Initialize the NewsAPI client
    try:
        newsapi = NewsApiClient(api_key=api_key)
    except Exception as e:
        print(f"Error initializing NewsAPI client: {e}")
        return []

    try:
        # Fetch top headlines related to the query
        # We search for English articles and sort by relevance
        all_articles = newsapi.get_everything(
            q=query,
            language='en',
            sort_by='relevancy',
            page_size=20  # Get 20 articles
        )

        articles_list = []
        for article in all_articles['articles']:
            articles_list.append({
                'headline': article['title'],
                'link': article['url']
            })
        
        return articles_list

    except Exception as e:
        print(f"An error occurred while fetching news: {e}")
        return []

if __name__ == '__main__':
    # We can make the query more specific for better results
    aapl_news = fetch_news_articles('Apple Inc stock')
    
    if aapl_news:
        print(f"Found {len(aapl_news)} news articles for 'Apple Inc stock':")
        print(json.dumps(aapl_news, indent=4))
    else:
        print("No news articles found or an error occurred.")