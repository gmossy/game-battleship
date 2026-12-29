# Battleship

Two separate versions of the same game. They share the rules but do not talk to each other.

| Path | What it is | How to run it |
|---|---|---|
| `backend/battleship.py` | The original Python game, played in a terminal. Standard library only. | `python3 backend/battleship.py` |
| `frontend/index.html` | The visual version. HTML, CSS, JavaScript and ship drawings in one file. | Open it in a browser |

The visual version runs its game logic in the browser, so it needs no server. It loads its two
fonts from Google Fonts and falls back to system fonts offline. The best score is kept in the browser.

Online copy (private unless shared): https://claude.ai/artifact/BKVTsyTZjvKkNzMmCLVjdv
