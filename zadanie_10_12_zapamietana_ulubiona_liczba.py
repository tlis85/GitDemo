# 10.12
from pathlib import Path
import json

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/zadanie_10_12_ulubiona_liczba.json')
if path.exists():
    contents = path.read_text(encoding='utf-8')
    number = json.loads(contents)
    print(f'Twoja zapisana ulubiona liczba to {number}.')
else:
    number = input('Nie odnaleziono infomacji o ulubionej liczbie.\n ' \
    'Podaj swoją ulubioną liczbę: ')
    contents = json.dumps(number)
    path.write_text(contents)
    print(f'Twoja ulubiona liczba {contents} została zapisana.')