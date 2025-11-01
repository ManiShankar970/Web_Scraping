import requests
from bs4 import BeautifulSoup

# Function to scrape Eenadu website
def scrape_eenadu():
    # URL of Eenadu's news website
    url = "https://www.eenadu.net/"
    
    # Send a GET request to fetch the raw HTML content
    response = requests.get(url)
    print(response.text)
    
    # Check if the request was successful (HTTP status code 200)
    if response.status_code == 200:
        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        print(soup)
        
        # Find headlines (update the selector based on actual structure)
        # This is just an example based on Eenadu's common HTML structure for news
        headlines = soup.find_all('a', class_='news-title')  # Example selector
        
        # Loop through and print the headlines
        for idx, headline in enumerate(headlines, 1):
            headline_text = headline.get_text(strip=True)
            headline_url = headline.get('href')
            print(f"{idx}. {headline_text} - URL: {headline_url}")
    
    else:
        print("Failed to retrieve the website. HTTP Status Code:", response.status_code)

scrape_eenadu()
