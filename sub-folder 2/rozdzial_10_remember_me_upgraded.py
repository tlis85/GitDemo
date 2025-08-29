from pathlib import Path
import json

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/username.json')
if path.exists():
    contents = path.read_text()
    username = json.loads(contents)
    print(f'Witamy ponownie, {username}!')
else:
    username = input('Jak masz na imię? ')
    contents = json.dumps(username)
    path.write_text(contents)
    print(f'Twoje imię zostało zapisane i będzie używane później, {username}!')