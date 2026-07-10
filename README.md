# ⚡ Spark Arena — take-home starter kit

Your bot, your file, your rules. Matches run on the class arena.

## Get autocomplete while you edit

Open this folder in **VS Code** — or, with zero installs, go to
**https://vscode.dev** in a browser and open this folder. Then edit
`my_bot.py`: type `state.` and the autocomplete shows you everything your
bot can know (hover anything for a plain-English explanation).

> On vscode.dev, click `arena/tron.py` open in a tab once first — the
> browser version of the hints engine only reads open files.

The `arena/` folder here is just the API reference that powers the
autocomplete — it's the same file the real arena uses.

## Fight!

Back on the class arena page, either paste your code into the editor, or —
if you keep this folder in a **public GitHub repo** — paste your repo link
into the 🔗 bar once, and every Fight will fetch your latest push
(keep your bot's file named `my_bot.py` at the top of the repo).

## When the arena gets new features

Run `python3 update.py` — it fetches the newest game files (API,
autocomplete hints, this README). Your `my_bot.py` is never touched.
