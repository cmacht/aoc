import os.path
import requests
from pathlib import Path

day = 1
year = 2026
url = f'https://adventofcode.com/{year}/day/{day}/input'
cookie = '''
53616c7465645f5fa95c8d7c1974bde6a34ee0a133392f842f3919024bfa64c8f7da82b4e90e75a88efb920a674576343698c8e182a1b59c456197cc36e16594
'''
s = requests.Session()
s.cookies.set('session', cookie.strip())
r = s.get(url)

if r.status_code != 200:
    raise ConnectionRefusedError(r.text)

path = Path(f'{day}')
if not os.path.exists(path):
    os.makedirs(path)

file = path / 'input'
with open(file, 'a+') as f:
    f.write(r.text)

files = ['test', f'puzzle{day}.py']
for file in files:
    with open(path / file, 'w') as f:
        pass
