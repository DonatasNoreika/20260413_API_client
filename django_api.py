import requests

# r = requests.get("http://127.0.0.1:8000/posts/")
#
# print(r.json())
#
# if r.status_code not in range(400, 600):
#     for straipsnis in r.json():
#         print(straipsnis['title'])
#         print(straipsnis['body'])
#         print("---------------------")

# data = {
#     "user": 2,
#     "title": "Su registracija naujas postas",
#     "body": "Labas rytas"
# }
#
# r = requests.post("http://127.0.0.1:8000/posts/", data=data)
#
# print(r.json())

r = requests.get("http://127.0.0.1:8000/posts/1/")

print(r.json())

# r = requests.delete("http://127.0.0.1:8000/posts/4/")


# data = {
#     "user": 1,
#     "title": "Antras TEST iš Python: pakeistas",
#     "body": "TESTUOJU 2. Pakeistas"
# }
#
# r = requests.put("http://127.0.0.1:8000/posts/5/", data=data)
#
# print(r.json())