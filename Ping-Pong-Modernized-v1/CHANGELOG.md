# Modernisation changes

- Replaced the CPU-dependent infinite `while` loop with a responsive `ontimer` game loop.
- Removed the missing frame delay that made the original ball move unpredictably fast.
- Added held-key input so both players can move smoothly and simultaneously.
- Prevented paddles from leaving the court.
- Replaced distance-only paddle collision detection with rectangle overlap checks.
- Prevented repeated paddle collisions while the ball is still inside a paddle.
- Added hit-position-based bounce angles and controlled speed progression.
- Added start, pause, restart, point, and game-over states.
- Added a first-to-seven win condition.
- Updated the visual design while keeping the project in Python Turtle.
- Added GitHub-ready documentation and ignore rules.
