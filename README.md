# Battleship

Play online: https://gmossy.github.io/game-battleship/

## Playing on separate devices

1. One player opens the link, types a name, picks 2 to 6 players and presses **Start a game**.
2. The invite link is copied automatically. They paste it into a text or email to the others.
3. The others open the invite link, type a name and press **Join game**.
4. The game starts by itself when everyone has joined. With 3 or more places, the first player can also start early.

Picking 1 player goes straight to a game against the computer.
While waiting, the first player can play the computer. The invite stays open, and the shared game opens
by itself when everyone has joined.

The game runs in the browser of the player who started it, so that page must stay open. Rows are
A to J and columns 1 to 10. There are also modes for one device: vs computer, taking turns, and solo.

## Files

| Path | What it is |
|---|---|
| `index.html` | Short start page that opens the newest game |
| `frontend/index.html` | The game: HTML, CSS, JavaScript and ship drawings in one file |
| `backend/battleship.py` | The original Python game, played in a terminal: `python3 backend/battleship.py` |

## How devices connect

There is no server of our own. Devices connect directly with [PeerJS](https://peerjs.com), whose free
service introduces them. If a network blocks that, encrypted messages go through the free public
MQTT broker at broker.emqx.io. Both libraries load from jsDelivr, and fonts from Google Fonts.
Scores are kept in each browser.
Sounds are generated in the browser, so there are no audio files.
