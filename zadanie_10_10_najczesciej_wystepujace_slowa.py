# 10.10
from pathlib import Path

file_locations = ['C:/Users/Lisu/Desktop/projekty_pythona/kopciuszek.txt', 
                  'C:/Users/Lisu/Desktop/projekty_pythona/poloch.txt', 
                  'C:/Users/Lisu/Desktop/projekty_pythona/7dwarves.txt', 
                  'C:/Users/Lisu/Desktop/projekty_pythona/romeojulia.txt',
                  'C:/Users/Lisu/Desktop/projekty_pythona//balady.txt']

for file in file_locations:
    path = Path(file)
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f'\nPlik {path} nie odnaleziony.\n')
    else:
        word_count = contents.count('za')
        print(f'\nIlość słów "za" w pliku {path}: {word_count}\n')

        word_count = contents.lower().count('za')
        print(f'Ilość słów "za" w pliku {path}: {word_count}\n'
              '(przy uprzednim użyciu konwersji .lower())\n')

        word_count = contents.count('Za')
        print(f'Ilość słów "Za" w pliku {path}: {word_count}\n')

        word_count = contents.count('za ')
        print(f'Ilość słów "za " w pliku {path}: {word_count}\n')

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')
