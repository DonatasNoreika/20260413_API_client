import requests

r = requests.get('http://api.open-notify.org/astros.json')
for zmogus in r.json()['people']:
    print(zmogus['name'], zmogus['craft'])