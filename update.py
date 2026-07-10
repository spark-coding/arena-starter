"""Get the newest Spark Arena game contract (API, docs) into this folder.

Run:   python3 update.py

Your my_bot.py is NEVER touched — only the arena files update.
"""
import pathlib
import time
import urllib.request

BASE = "https://raw.githubusercontent.com/spark-coding/arena-starter/main/"
FILES = ['.devcontainer/devcontainer.json', 'README.md', 'arena/__init__.py', 'arena/tron.py', 'update.py']

here = pathlib.Path(__file__).resolve().parent
for name in FILES:
    url = f"{BASE}{name}?nocache={int(time.time())}"
    try:
        data = urllib.request.urlopen(url, timeout=10).read()
    except OSError as e:
        print(f"  couldn't get {name} ({e}) — check the Wi-Fi, try later")
        continue
    path = here / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        print(f"  up to date   {name}")
    else:
        path.write_bytes(data)
        print(f"  UPDATED      {name}")
print("Done! (If update.py itself just updated, run it once more.)")
