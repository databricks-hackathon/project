from bs4 import BeautifulSoup
import requests as req
import json

headers = {
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}

def extract_news_titles(soup):
    """Extract news titles from search results page"""
    titles = []
    
    # Find h4 elements with 's-title' in the class name
    h4_elements = soup.find_all('h4', class_=lambda x: x and 's-title' in x)
    
    for h4 in h4_elements:
        # Find the <a> tag within the h4
        link = h4.find('a')
        if link:
            title_text = link.get_text(strip=True)
            if title_text:
                titles.append(title_text)
    
    return titles

def scrape_news_titles(keywords=None, pages_per_keyword=1):
    """Scrape news titles from Yahoo search results"""
    if keywords is None:
        keywords = [
            "montreal news",
            "montreal events",
            "montreal food",
            "montreal fashion",
            "montreal travel",
            "montreal music",
            "montreal art",
            "montreal culture",
            "montreal fashion",
            "montreal roads",
            "montreal traffic",
            "montreal weather",
            "montreal politics",
            "montreal economy",
            "montreal education",
            "montreal healthcare",
            "montreal environment",
            "montreal crime",
        ]
    
    all_titles = []

    for keyword in keywords:
        print(f"\nSearching news for: {keyword}")
        
        for page in range(pages_per_keyword):
            b_param = 10 * page
            # Search for news articles with the keyword
            url = f"https://ca.news.search.yahoo.com/search?p={keyword}+news&b={b_param}"
            print(f"Searching: {url}")

            try:
                response = req.get(url, headers=headers, timeout=10)
                soup = BeautifulSoup(response.text, 'html.parser')
                titles = extract_news_titles(soup)
                all_titles.extend(titles)
                print(f"  Page {page+1}: Found {len(titles)} titles")
                
            except Exception as e:
                print(f"  Error on page {page+1}: {e}")

    # Remove duplicates while preserving order
    seen = set()
    unique_titles = []
    for title in all_titles:
        title_lower = title.lower()
        if title_lower not in seen:
            seen.add(title_lower)
            unique_titles.append(title)

    return unique_titles

def save_titles_to_file(titles, filename='news_titles.txt'):
    """Save titles to a text file"""
    with open(filename, 'w', encoding='utf-8') as f:
        for title in titles:
            f.write(f"{title}\n")
    print(f"Saved {len(titles)} titles to {filename}")

if __name__ == "__main__":
    # Scrape news titles
    titles = scrape_news_titles()
    
    # Save to file
    save_titles_to_file(titles)
    
    print(f"\nTotal unique titles found: {len(titles)}")
    print("\nFirst 5 titles:")
    for i, title in enumerate(titles[:5], 1):
        print(f"{i}. {title}")

    
    # save to ../data/news.json as a structured json - array of json objects with title and url
    with open('../data/news.json', 'w') as f:
        json.dump([{
            "title": title,
        } for title in titles], f, indent=4)