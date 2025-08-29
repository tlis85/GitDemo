# 10.13
from pathlib import Path
import json

user_dictionary = {

}

f_name = input('Podaj swoje imię: ')
l_name = input('Podaj swoje nazwisko: ')
age = int(input('Podaj swój wiek: '))

user_dictionary['first_name'] = f_name
user_dictionary['last_name'] = l_name
user_dictionary['age'] = age

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/zadanie_10_13_slownik_uzytkownika.json')
contents = json.dumps(user_dictionary)
path.write_text(contents)

contents = path.read_text(encoding='utf-8')
retrieved_dictionary = json.loads(contents)
print(f'The retreived user dictrionary from the file is: \n{retrieved_dictionary}')

print(type(retrieved_dictionary))