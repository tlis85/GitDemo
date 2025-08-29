# 10.11
from pathlib import Path
import json

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/zadanie_10_11_ulubiona_liczba.json')
try:
    contents = path.read_text()
except FileNotFoundError:
    print(f'Nie wykryto takiego pliku {path}.')
else:
    number = json.loads(contents)
    print(f'Znam Twoją ulubioną liczbę, to {number}.')