import requests
import json
from datetime import datetime

def get_space_station_data() -> dict:
    """
    Fetch Democracy Space Station data from the GraphQL API.

    Returns:
        dict: JSON response from the API.
    """

    url = "https://truthenforcers.com/api/graphql"

    params = {
        "operationName": "spaceStationDss",
        "variables": json.dumps({}),
        "extensions": json.dumps({
            "persistedQuery": {
                "version": 1,
                "sha256Hash": (
                    "c27775302f6624da4aa0b4021f2a9e0a6"
                    "a1cf36a3f2a8429eef31d1c430c9933"
                )
            }
        })
    }

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "Referer": "https://truthenforcers.com/space-stations/dss",
        "Graphql-Preflight": "1",

        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/157.0.0.0 Safari/537.36"
        ),

    }

    response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    return response.json().get("data").get("spaceStation")

cookie = "csrftoken=b8e8ff85-a627-40a8-9966-5c284b2c5d25; __Secure-MoT-Session=pfvdnyefmbqx4bu6bab6xo2nsh29py2w9n09egguet1kbvx0xt3r0go53sgu8dr6"
csrf_token = "b8e8ff85-a627-40a8-9966-5c284b2c5d25"

def format_option(option):
    num = option["voteFraction"] * 100
    return {"Planet": option["planet"]["name"],
            "Percentage": f"{num:.2f}%"}
    
def parse_dss_votes():
    try:
        data = get_space_station_data()
        # print(json.dumps(data, indent=4))
        election_data = data.get("currentElection")
        vote_ends = int(datetime.fromisoformat(election_data.get("ends")).timestamp())
        options = election_data.get("options")
        votes = [format_option(i) for i in options]
        return vote_ends, votes

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        
if __name__ == '__main__':
    vote_ends, votes = parse_dss_votes()
    print(vote_ends)
    print(votes)