from pathlib import Path
import json

username = input('Jak masz na imię: ')

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/username.json')
contents = json.dumps(username)
path.write_text(contents)

print(f'Twoje imię zostało zapisane i będzie używane później, {username}!')