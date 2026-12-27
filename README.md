# Pocket hoops

A 3D one-on-one streetball game that runs in your browser, on phones and laptops. First to 21 wins.

**[Play it now](https://erfanhkimi.github.io/Pocket-hoops/)**

![A jump shot over a defender on the Sunset block court](docs/game.jpg)

## Play

**In your browser:** open [erfanhkimi.github.io/Pocket-hoops](https://erfanhkimi.github.io/Pocket-hoops/) on a phone or laptop.

**From the code:** download or clone this repo and open `index.html`. There is nothing to install or build.

**From the code, on a phone:** connect the phone and the laptop to the same Wi-Fi, run this in the project folder, then open `http://<your laptop's IP address>:8000` on the phone.

```
python -m http.server 8000
```

## Features

- **Twelve builds:** Shooter, Slasher, Stopper, Handler, Big, All-round, Stretch big, 3 and D, Post scorer, High flyer, Mid-ranger and Pickpocket.
- **Seventeen opponents:** each with their own look, ratings and habits, from Slim, who only shoots, to Dozer, who only backs you down.
- **Timed shooting:** let go in the green. How closely you are guarded matters too, and a ring at the ball handler's feet shows it.
- **Lots of moves:** crossovers, hesis, spins, step backs, fadeaways, post moves, floaters, euro steps, windmills and more.
- **Rules:** shooting fouls, reaching fouls, charges, free throws, travels and goaltending. Set how strict they are, or turn them off.
- **Heat check:** make three in a row and you catch fire.
- **Street run:** take one build through six opponents, then eleven challengers, upgrading it and picking perks along the way.
- **Tournament:** eight players, three rounds, one loss and you're out. Tune your build first and pick a boost after every win. The final is under the lights.
- **My player:** choose a name, number, hair, skin and shoes.
- **Two players:** play a friend on one laptop, with keys you can change or with controllers.
- **Practice:** free shooting, a live defender, or a 60-second spot challenge.
- **Locker:** beat Street run opponents and win tournaments to unlock jerseys, balls and courts.
- **Dunk replays** in slow motion, and music that changes with the court.

| Dunk replay | Beach court, two players |
|---|---|
| ![Slow-motion replay of a tomahawk dunk](docs/replay.jpg) | ![Two players on the beach court](docs/beach.jpg) |

## Controls

| | Touch | Keyboard |
|---|---|---|
| Move | Drag on the left | W A S D or arrows |
| Sprint | Push the stick further | Shift |
| Shoot | Hold **Shoot**, let go in the green | Hold Space, let go in the green |
| Pump fake | Tap **Shoot** | Tap Space |
| Dribble move | **Dribble** plus a direction | E plus a direction |
| Post up | Hold **Dribble** near the hoop | Hold E near the hoop |
| Steal | **Steal** | E |
| Jump for a block or rebound | **Jump** | Space |
| Pause | **Pause** | Esc or P |

Hold a direction as you jump to fade away or lean in. At the rim, press sideways or back as you shoot for fancier finishes. The Practice screen has the full move list.

### Two players on one laptop

| | Player 1 | Player 2 |
|---|---|---|
| Move | W A S D | Arrows |
| Shoot, jump | Space | `/` |
| Dribble, steal, post up | E | `.` |
| Sprint | Left Shift | `,` |

You can change every key on the 2 players screen. With one controller plugged in, it plays as Player 2. With two, each player gets one.

## Project layout

- `index.html`: the whole game
- `lib/three.min.js`: [three.js](https://threejs.org) r128
- `tests/sim.py`: a bot that plays full games and prints box scores
- `archive/`: an earlier 2D version

To run the bot:

```
pip install playwright
playwright install chromium
python tests/sim.py
```

## Credits

Built with [three.js](https://threejs.org), used under the [MIT License](lib/three-LICENSE.txt). Fonts are Saira Condensed and Permanent Marker from Google Fonts. All music and sound effects are generated in code.

The players and opponents are made up. This game is not connected to any league, team or real player.
