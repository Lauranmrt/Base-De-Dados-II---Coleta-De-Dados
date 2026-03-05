import requests

url = "https://deckofcardsapi.com/api/deck/new/"
response = requests.get(url)

dados = response.json()
print(dados)