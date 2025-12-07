import numpy as n
import requests as r

print("Hello buddy, this is my new project")
print("numpy")
print(n.abs(-2))

print("I'm using request")
resp = r.get('https://jsonplaceholder.typicode.com/todos/1')
print(resp.json())