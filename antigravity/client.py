import requests

url = input("URL Giriniz: ")

response = requests.get(
    "http://127.0.0.1:8000/title",
    params={"url": url}
)

print(response.json())