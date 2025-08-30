from pathlib import Path
import json

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/username.json')
contents = path.read_text()
username = json.loads(contents)

print(f'Witamy ponownie, {username}!')


print('CHANGE HERE TO TEST GIT')
