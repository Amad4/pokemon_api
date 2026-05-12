import httpx
def list_all_resources():
    """ Fetches all resource categories from the PokeAPI root endpoint and prints them."""
    response = httpx.get("https://pokeapi.co/api/v2/")
    data = response.json()
    for name, info in data.items():
        print(name, info)

def inspect_resource(endpoint, identifier):
    """Fetches and prints all fields for a specific PokeAPI resource.

    Args: 
        endpoint: The resource category to query (eg. "pokemon", "ability", "type").
        identifier: The name or ID of the specific resource(e.g. 'ditto', "overgrow")
    """
    url = "https://pokeapi.co/api/v2/" + endpoint + "/" + identifier
    response = httpx.get(url)
    data = response.json()
    for key, value in data.items():
        print(key, value)

list_all_resources()
inspect_resource("pokemon", "ditto")

