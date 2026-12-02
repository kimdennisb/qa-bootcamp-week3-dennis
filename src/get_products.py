import requests

r = requests.get("https://api.practicesoftwaretesting.com/products",timeout=10)

print("Status code: ", r.status_code)

response  = r.json()

print("Total is: ",response.get("total"))

r = requests.get("https://api.practicesoftwaretesting.com/carts/01m8vc6g52j0ez19zbe76p3beg",timeout=10)

print(r.status_code)