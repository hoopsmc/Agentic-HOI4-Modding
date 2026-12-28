# Known limits

What this package does not do yet, or has not been tested on. Each line says what is true today, so you do not find out by running into it.

## Tools

- **HOI4 Live Tools 1.6.0.** The Windows x64 and Apple silicon readers require HOI4 1.20.3.0.bb4c (9926). Windows clock and state queries can fall back to other sources. Check the source before comparing values. On macOS, some windows and controls remain unavailable, including event option buttons. See [the verified limits](https://github.com/hoopsmc/HOI4-Live-Tools/blob/v1.6.0/docs/STATUS.md). Keep the existing Linux installation pending verification of its reader on 9926.
- **Intel Macs.** HOI4 Agent Tools ships an Intel Mac engine since 4.22.3, but the kit's bootstrap still refuses Intel Macs and the engine has not been run on one. Intel Macs stay unsupported.

## 3D

- **Platforms.** The 3D workflow runs on Windows, Apple silicon Macs and Linux from HOI4 Agentic Setup 1.0.0 on, and not on Intel Macs.
- **Unit sounds.** Every animated unit gets a base-game sound effect wired to move, attack and death. Nobody has listened to them in the game, so the timing against the animation and the move and death sounds are not proven. One sound effect (a 4.4 second rumble) serves attack, defend and death.

## The benchmark proof mod

One prompt on Sonnet built a mod that passed the kit's gate. What it left partial:

- **Not run in the game by the agent.** It writes an in-game checklist for you to run. A later game load of the proof mod found two errors in character roles, which the kit now checks for.
- **Art is placeholder** (flag and portraits) unless you set up an image route, and scripted windows are text on a vanilla frame.
- **Balance is untuned.** Relic gain is slow, the AI strategy is thin, and some event text conditions may never show.
