# Neon Pong

A modernised two-player Ping Pong game built with Python's standard `turtle` module. The project keeps the original object-oriented structure while improving the physics, controls, visuals, and game flow.

## Features

- Smooth timer-based game loop at approximately 60 FPS
- Simultaneous held-key movement for both players
- Paddles that remain inside the court
- Reliable rectangle-based paddle collision detection
- Bounce angles based on where the ball hits the paddle
- Gradual ball-speed increase with a safe maximum
- Pause, restart, start screen, point messages, and winner screen
- First player to 7 wins
- No external packages or asset files required

## Controls

| Action | Player 1 | Player 2 |

| Move up | `W` | `↑` |

| Move down | `S` | `↓` |

| Start match | `Space` | `Space` |

| Pause or resume | `P` | `P` |

| Restart match | `R` | `R` |

| Close game | `Esc` | `Esc` |

## Run in VS Code

1. Open this entire folder in VS Code.
2. Install the Microsoft Python extension.
3. Open `main.py`.
4. Run the file using the play button, or use the terminal:

### Windows

```bash
python main.py
```

### macOS or Linux

```bash
python3 main.py
```

The game uses only Python's standard library. On some Linux installations, Tk support may need to be installed separately for `turtle` to open a window.

## Portfolio notes
I made an initial ping pong game, but it was very outdated and had weird ball physics. 
This version was cleaned and modernised and WAY more fun.
