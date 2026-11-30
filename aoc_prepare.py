import os.path
import requests
from pathlib import Path

day = 1
year = 2025
url = f'https://adventofcode.com/{year}/day/{day}/input'
cookie = '''
53616c7465645f5f7f6464a40b7a22b43e275030c6768b5bb37327c8969c7db4420cbc05249a6d92f57896565bfcd257b2c29dfa8055d6cf7f131b3832bc76bf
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
