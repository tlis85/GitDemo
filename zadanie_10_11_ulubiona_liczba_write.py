# 10.11
from pathlib import Path
import json

number = int(input('Podaj ulubioną liczbę: '))

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/zadanie_10_11_ulubiona_liczba.json')
contents = json.dumps(number)
path.write_text(contents)