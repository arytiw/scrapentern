import requests
from bs4 import BeautifulSoup

def search_jobs(query: str) -> list[dict]:
    """
    Scrapes the top 10 job listings from Internshala based on the query.
    Returns a list of dictionaries containing title, company, and location.
    """
    # Format the query for the URL
    formatted_query = query.replace(" ", "-").lower()
    url = f"https://internshala.com/jobs/keywords-{formatted_query}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }
    
    jobs = []
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return []
            
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Internshala uses 'individual_internship' class for both internships and jobs
        job_cards = soup.find_all("div", class_="individual_internship")
        
        for card in job_cards[:10]:
            # Title extraction
            title_elem = card.find("h3", class_="heading_4_5")
            title = title_elem.get_text(strip=True) if title_elem else "N/A"
            
            # Company extraction
            company_elem = card.find("a", class_="link_display_like_text")
            if not company_elem:
                company_elem = card.find("div", class_="company_name")
            company = company_elem.get_text(strip=True) if company_elem else "N/A"
            
            # Location extraction
            location_elem = card.find("a", class_="location_link")
            location = location_elem.get_text(strip=True) if location_elem else "N/A"
            
            if title != "N/A":
                jobs.append({
                    "title": title,
                    "company": company,
                    "location": location
                })
                
    except Exception:
        # Silently handle exceptions as per requirements
        return []
        
    return jobs
