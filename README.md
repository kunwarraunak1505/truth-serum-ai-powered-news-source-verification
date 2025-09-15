# Truth Serum: AI-Powered News Source Verification

**Overview:**

Truth Serum is a lightweight browser extension designed to combat the spread of misinformation.  This project aims to develop a tool that instantly analyzes the credibility of online news articles by cross-referencing them against a database of reputable sources using machine learning techniques.  The extension will provide users with a clear indication of the article's trustworthiness, helping them make informed decisions about the information they consume.

**How to Run:**

This project requires Python 3.x. To run the application locally, follow these steps:

1. **Clone the repository:** `git clone <repository_url>`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the application:** `python main.py`

**Note:** This will launch the core logic of the extension.  Integration with a browser as a full extension requires further development and is not included in this initial release.  This README focuses on the core AI functionality.

**Example Output:**

The core script (`main.py`) will output a JSON object containing the analyzed article's URL, a credibility score (e.g., a percentage representing trustworthiness), and a summary of the cross-referencing results.  For example:

```json
{
  "url": "https://www.example.com/article",
  "credibility_score": 0.85,
  "source_analysis": {
    "source_a": {"credibility": 0.9, "matching_statements": 3},
    "source_b": {"credibility": 0.7, "matching_statements": 2},
    "source_c": {"credibility": 0.8, "matching_statements": 1}
  }
}
```

A higher credibility score indicates greater trustworthiness based on the analysis of multiple sources.  The `source_analysis` section provides a detailed breakdown of the individual sources consulted and their contribution to the overall score.


**Future Development:**

* Browser extension integration (Chrome, Firefox, etc.)
* Improved user interface for presenting results within the browser
* Expansion of the reputable source database
* Refinement of the machine learning model for increased accuracy


**Contributing:**

Contributions are welcome! Please feel free to open issues or submit pull requests.  Before contributing, please review the [Contribution Guidelines](CONTRIBUTING.md) (if available).