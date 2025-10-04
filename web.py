import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://www.telangana.gov.in"
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def fetch_telangana_government_schemes():
    response = requests.get(BASE_URL, headers=HEADERS)

    if response.status_code != 200:
        print(f"Failed to fetch Telangana portal: {response.status_code}")
        return

    soup = BeautifulSoup(response.content, "html.parser")

    # Look for links with "scheme", "welfare", "development", or similar in the text or href
    possible_keywords = ['scheme', 'welfare', 'development', 'program', 'benefit']

    schemes = []

    for a in soup.find_all("a", href=True):
        text = a.get_text(strip=True)
        href = a['href'].strip()
        lower_text = text.lower()
        lower_href = href.lower()

        if any(keyword in lower_text or keyword in lower_href for keyword in possible_keywords):
            full_url = urljoin(BASE_URL, href)
            schemes.append({
                "title": text or "No title",
                "url": full_url
            })

    if not schemes:
        print("No schemes found on Telangana government portal.")
    else:
        print(f"🗂️ Telangana Government Schemes Found ({len(schemes)}):\n")
        for scheme in schemes:
            print(f"- {scheme['title']}\n  🔗 {scheme['url']}\n")

# Run the function
fetch_telangana_government_schemes()
