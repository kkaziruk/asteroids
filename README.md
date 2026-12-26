![Asteroids, the arcade game in Python](docs/header.png)

# Asteroids

The arcade classic in Python and Pygame. Fly, turn, shoot, and split big rocks into faster small ones.

![Gameplay](docs/gameplay.gif)

Started as a guided project on [Boot.dev](https://www.boot.dev), then extended with scoring, a background, screen wrap, reverse thrust and tests.

## Play

```bash
pip install -r requirements.txt
python main.py
```

| Key | Action |
|---|---|
| `W` / `S` | Forward / reverse |
| `A` / `D` | Turn |
| `Space` | Shoot |

Large rocks score 10, medium 5, small 2. One hit ends the game.

## How it works

- **Frame-rate independent.** Every speed is in pixels per second and multiplied by the time since the last frame, so the game plays the same on any machine.
- **One class for everything that moves.** The ship, shots and asteroids extend `CircleShape`, which handles position, velocity, collision and leaving the screen.
- **Sprite groups as the wiring.** Each class declares the groups it belongs to, and the main loop updates and draws groups without knowing what is in them.
- **Splitting.** A hit asteroid becomes two smaller ones, turned 20 to 50 degrees apart from its path and 20% faster.
- **Cleanup.** Shots and asteroids are removed once they are fully off screen, so a long game does not slow down.

## Test

```bash
python -m unittest
```

The tests run without a display and cover movement, wrapping, fire rate, cleanup and splitting.
