from pathlib import Path
import json

numbers = [2, 3, 5, 7, 11, 13]

path = Path('C:/Users/Lisu/Desktop/projekty_pythona/numbers.json')
contents = json.dumps(numbers)
path.write_text(contents)

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')

print('CHANGE HERE TO TEST GIT')
