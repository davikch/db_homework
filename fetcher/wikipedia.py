import requests

timeout = (10, 20)

headers = {'User-Agent': 'MoviesFEFUHometaskBot/0.0'}
def fetch_wikipage(movie_name):
    # https://www.mediawiki.org/wiki/API:Opensearch#Python
    url = "https://en.wikipedia.org/w/api.php?action=opensearch&" + \
    f"search={movie_name}&limit=1&format=json"
    response = requests.get(url, headers=headers, timeout=timeout)

    if not response.content:
        return ""
    print(response.content)

    if not response.json()[3]:
        return ""

    return response.json()[3][0]
