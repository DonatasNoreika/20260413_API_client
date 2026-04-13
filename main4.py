import requests
import json
import webbrowser as wb

API_key = '14795746-624081efd179b5bd9be0efe43'


def open_first(query):
   payload = {'key': API_key, 'q': query, 'img_type': 'photo', 'pretty': 'true'}
   r = requests.get('https://pixabay.com/api/', params=payload)
   json_str = r.text
   result = json.loads(json_str)
   wb.open_new_tab(result['hits'][0]['largeImageURL'])

open_first('dog')