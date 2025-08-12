import requests
import os

for i in ["pdf","png"]:
    if not os.path.exists(f"./{i}"):
        os.mkdir(i)
        print("Downloading........",i)

    ="https://images.hindustantimes.com/img/2022/07/06/550x309/dhoni-2016-getty_1654515327472_1657137509048.jpg"

req=requests.get(url)
with open("./png/img.png","wb") as file:
    file.write(req.content)