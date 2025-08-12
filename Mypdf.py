import requests
import os

for i in ["pdf","png"]:
    if not os.path.exists(f"./{i}"):
        os.mkdir(i)
        print("Downloading....",i)

url="https://www.tcs.com/content/dam/tcs/investor-relations/financial-statements/2023-24/ar/annual-report-2023-2024.pdf"
req=requests.get(url)
with open("./pdf/document.pdf","wb") as file:
    file.write(req.content)