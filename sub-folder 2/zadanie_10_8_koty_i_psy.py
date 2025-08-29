# 10.8
from pathlib import Path

file_locations = ['C:/Users/Lisu/Desktop/projekty_pythona/cats.txt', 
                  'C:/Users/Lisu/Desktop/projekty_pythona/parrots.txt', 
                  'C:/Users/Lisu/Desktop/projekty_pythona/dogs.txt']

for file in file_locations:
    path = Path(file)
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f'\nNie znaleziono pliku {path}.\n')
    else:
        print(contents)