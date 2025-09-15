import requests
from bs4 import BeautifulSoup
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

# Download necessary NLTK data (only needs to be done once)
try:
    stop_words = stopwords.words('english')
    stemmer = PorterStemmer()
except LookupError as e:
    print(f"Error: {e}. Please download the necessary NLTK data using nltk.download('punkt') and nltk.download('stopwords')")
    exit(1)


def fetch_article_text(url):
    """Fetches the text content of a news article from a given URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        soup = BeautifulSoup(response.content, 'html.parser')
        text = ' '.join([p.get_text() for p in soup.find_all('p')])
        return text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching article: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None


def preprocess_text(text):
    """Preprocesses the text by tokenizing, removing stop words, and stemming."""
    tokens = word_tokenize(text.lower())
    filtered_tokens = [w for w in tokens if not w in stop_words and w.isalnum()]
    stemmed_tokens = [stemmer.stem(w) for w in filtered_tokens]
    return ' '.join(stemmed_tokens)


# Sample news articles (replace with actual data in a real application)
articles = {
    "article1": {
        "url": "https://www.example.com/article1",  # Replace with real URLs
        "source": "Example News",
        "text": "This is a sample news article about a very important topic.  It's completely factual."
    },
    "article2": {
        "url": "https://www.anothersite.com/article2", # Replace with real URLs
        "source": "Another News Source",
        "text": "This is another article.  It might contain some misinformation."
    }
}

# Simulate credibility check (replace with actual credibility assessment logic)
credibility_scores = {}
for article_id, article_data in articles.items():
    text = article_data.get('text')
    if text:
        preprocessed_text = preprocess_text(text)
        # Placeholder for complex credibility assessment.  Replace with your ML model.
        score = len(preprocessed_text) / 100  # Simulate a score based on text length
        credibility_scores[article_id] = score

# Print results (replace with browser extension integration)
for article_id, score in credibility_scores.items():
    print(f"Article {article_id}: Credibility score = {score:.2f}")