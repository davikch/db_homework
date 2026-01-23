import requests

timeout = (4, 10)

def fetch_wikipage(movie_name):
    # https://www.mediawiki.org/wiki/API:Opensearch#Python
    url = "https://en.wikipedia.org/w/api.php?action=opensearch&" + \
    f"search={movie_name}&limit=1&format=json"
    response = requests.get(url, timeout=timeout).json()

    return response[2][0]
