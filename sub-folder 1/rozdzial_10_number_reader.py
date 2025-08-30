from pathlib import Path
import json

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/numbers.json')
contents = path.read_text()
numbers = json.loads(contents)

print(numbers)
print(type(numbers))

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')
