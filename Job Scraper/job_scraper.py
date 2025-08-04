# Import libraries for scraping and data handling
import requests                                # For sending HTTP requests
from bs4 import BeautifulSoup                  # For parsing HTML
import pandas as pd                            # To store results in DataFrame

# Function to scrape jobs for a given keyword (e.g. "python")
def scrape_jobs(keyword='python'):
    # Construct the URL to fetch jobs from RemoteOK
    url = f"https://remoteok.com/remote-{keyword}-jobs"
    headers = {'User-Agent': 'Mozilla/5.0'}  # Header to mimic a normal browser request

    # Send request and load response content
    response = requests.get(url, headers=headers, verify=False)
    soup = BeautifulSoup(response.text, 'html.parser')  # Parse HTML

    jobs = []  # List to store extracted jobs

    # Each job posting is in a table row with class "job"
    for row in soup.find_all('tr', class_='job'):
        # Extract relevant elements
        title = row.find('h2')
        company = row.find('h3')
        link = row.find('a', class_='preventLink')

        # If all elements exist, save them
        if title and company and link:
            jobs.append({
                'Title': title.text.strip(),
                'Company': company.text.strip(),
                'Link': 'https://remoteok.com' + link['href']  # Make full link
            })

    # Return the job listings as a DataFrame
    return pd.DataFrame(jobs)

