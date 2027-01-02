import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

# Adding a User-Agent helps prevent basic bot-blocking
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

def get_top_headlines(url: str, limit: int = 5) -> list[str]:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Primary selector (update this if BBC changes its HTML structure)
    elements = soup.select('h2[data-testid="card-headline"]')

    # Fallback: if the specific attribute isn't found, grab all <h2> tags
    if not elements:
        elements = soup.find_all("h2")

    headlines = []
    seen = set()

    for el in elements:
        text = el.get_text(strip=True)
        # Filter out empty strings or duplicates
        if text and text not in seen:
            seen.add(text)
            headlines.append(text)
        if len(headlines) == limit:
            break

    return headlines

if __name__ == "__main__":
    print(f"Fetching top 5 headlines from {URL}...\n")
    try:
        top_5 = get_top_headlines(URL, limit=5)
        if not top_5:
            print("No headlines found. The selector may have changed or the site uses JavaScript.")
        else:
            for i, headline in enumerate(top_5, start=1):
                print(f"{i}. {headline}")
    except requests.RequestException as e:
        print(f"Error fetching page: {e}")