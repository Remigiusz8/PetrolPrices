from bs4 import BeautifulSoup
import pandas as pd
import requests

r = requests.get('https://www.autocentrum.pl/paliwa/ceny-paliw/')

print(f'getting petrol prices from {r.url}')

requestHTML = r.text

soup = BeautifulSoup(requestHTML, 'html.parser')

a = soup.table.tbody.find_all('a')
data = [i.string.strip() for i in a]


voivodeships = data[::6]
poland = voivodeships.pop()
petrols = []
v = []

for i in data:
    if i.isalpha() or '-' in i and len(i) > 1:
        if len(v) != 0:
            petrols.append(v.copy())
        v.clear()
    else:
        v.append(i)

datadict = {v: p for (v, p) in zip(voivodeships, petrols)}


dataframe = pd.DataFrame(datadict)

dataframe.to_csv("petrols.csv", index=False)