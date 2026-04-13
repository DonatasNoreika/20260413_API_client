import requests

# payload = {'q': "pep", 'page': 3}
data = {'name': 'Jonas', 'lastname': 'Jonaitis'}
r = requests.post('http://httpbin.org/post', data=data)

print(r.json())
