# Example Blueprint: Multiplayer Battle Game

- **Architecture:** Client (`scenes/`, `entities/`, `controllers/`, `ui/`, `assets/`) + Authoritative Game Server (matchmaking, state sync, anti-cheat validation).
- **Core Flows:** Launch -> Main Menu -> Matchmaking -> Gameplay Loop -> Pause/Game Over -> Rewards & Save Sync.
