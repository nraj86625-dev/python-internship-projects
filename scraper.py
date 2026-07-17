import requests
from bs4 import BeautifulSoup

def scraper():
    url = "http://quotes.toscrape.com/"
    print(f"Connecting to website: {url}...")
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            print("\n--- EXTRACTED QUOTES FROM WEBSITE ---")
            
            quote = soup.find('span', class_='text').text
            author = soup.find('small', class_='author').text
            
            print(f"Quote: {quote}")
            print(f"Author: {author}\n")
            print("Web scraping task completed successfully!")
        else:
            print(f"Failed to fetch data. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scraper()