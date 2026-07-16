"""

"""

import httpx
import json
import os   

DATA_DIR = 'data'

BASE_URL = "https://pokeapi.co/api/v2/"

def list_all_resources():
    """ Fetches all resource categories from the PokeAPI root endpoint and prints them."""
    response = httpx.get(BASE_URL)
    data = response.json()
    for name, info in data.items():
        print(name, info)

def inspect_resource(endpoint: str, identifier: str):
    """Fetches and prints all fields for a specific PokeAPI resource.

    Args: 
        endpoint: The resource category to query (eg. "pokemon", "ability", "type").
        identifier: The name or ID of the specific resource(e.g. 'ditto', "overgrow")
    """
    #url = BASE_URL + endpoint + "/" + identifier
    url = f"{BASE_URL}{endpoint}/{identifier}"
    response = httpx.get(url)
    data = response.json()
    for key, value in data.items():
        print(key, value)

# Ticket 5 ->

def fetch_all_pages(url: str):
    results = []
    next_url = url
    first_page = True
    while next_url:
        if first_page:
            response = httpx.get(next_url, params={"limit":100})
        else:
            response =  httpx.get(next_url)
        first_page = False
        if response.status_code == 429:
            print("Rate limited, skipping remaining pages for tihs resource")
            break
        data = response.json()
        results.extend(data.get("results", []))
        next_url = data.get("next")
    return results

def fetch_detail(url:str):
    try:
        response = httpx.get(url)
        if response.status_code == 429:
            print(f"Rate limited on {url}, skipping")
            return None 
        return response.json()
    except (httpx.ReadError, httpx.ConnectError):
        print(f"Connection error on {url}, skipping")
        return None
    
def download_all():
    os.makedirs(DATA_DIR, exist_ok=True)
    response = httpx.get(BASE_URL)
    categories = response.json()
    for name, info in categories.items():
        items = fetch_all_pages(info)
        print(f"Downloading {name}... {len(items)} items found")
        records = []
        for item in items:
            detail = fetch_detail(item['url'])
            if detail is not None:
                records.append(detail)
        file_path = os.path.join(DATA_DIR, f"{name}.json")
        with open(file_path, "w") as f:
            json.dump(records, f, indent=4)

if __name__ == "__main__":
    download_all()


