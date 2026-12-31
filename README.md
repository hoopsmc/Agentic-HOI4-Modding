<p align="center">
  <img src="https://raw.githubusercontent.com/hoopsmc/Agentic-HOI4-Modding/main/docs/images/logo.png" width="96" height="96" alt="Agentic HOI4 Modding">
</p>

<h1 align="center">Agentic HOI4 Modding</h1>

<p align="center">
  Tools, skills, specialist agents, an <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/tree/main/hoi4_wiki">offline wiki</a> and project instructions that let your coding agent build mods for <em>Hearts of Iron IV</em> (HOI4), Paradox's World War II strategy game.
</p>

<p align="center">
  <a href="https://hoi4factory.app/wiki/zin"><img src="docs/media/gallery/zin-giant-wide.webp" width="100%" alt="A giant with a fish club stands beside a walled town on the map of ZIN in Hearts of Iron IV"></a><br>
  <sub>In the game: a giant at the gates of a town in <a href="https://hoi4factory.app/wiki/zin">ZIN</a>, a fantasy total conversion in development.</sub>
</p>

<p align="center">
  <a href="https://hoi4factory.app/downloads"><img alt="Download HOI4 Agentic Setup" src="https://img.shields.io/badge/Download-HOI4%20Agentic%20Setup-2ea44f"></a>
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/releases/latest"><img alt="Kit release" src="https://img.shields.io/github/v/release/hoopsmc/Agentic-HOI4-Modding?label=Kit%20release&logo=github&color=1f6feb"></a>
  <br>
  <a href="https://discord.gg/rAXesGcT2t"><img alt="Discord" src="https://img.shields.io/badge/Discord-Join%20Community-7289da?logo=discord&logoColor=white"></a>
  <a href="https://www.youtube.com/@ChaosRedux"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-Chaos%20Redux-ff0000?logo=youtube&logoColor=white"></a>
  <a href="https://ko-fi.com/hoopsmccann"><img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-Support%20the%20Project-ff5e5b?logo=kofi&logoColor=white"></a>
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/issues"><img alt="Issues" src="https://img.shields.io/badge/Bugs%20%26%20Ideas-Issues-24292f?logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="#how-an-agent-knows-that-a-mod-works">How it works</a> ·
  <a href="#who-uses-it">Who uses it</a> ·
  <a href="#built-with-these-tools">Built with these tools</a> ·
  <a href="#3d-units-and-animation">3D gallery</a> ·
  <a href="#get-started">Get started</a> ·
  <a href="#inside-your-mod">Inside your mod</a> ·
  <a href="#hoi4-factory-tools">HOI4 Factory tools</a> ·
  <a href="#preview-a-mod-before-launching-hoi4">Previews</a><br>
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/catalog.md">Skills and agents</a> ·
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/manual-setup.md">Manual setup</a> ·
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/runtimes.md">Coding clients</a> ·
  <a href="https://hoi4factory.app/wiki/tools/modding-kit">Kit wiki</a>
</p>

## How an agent knows that a mod works

A HOI4 mod is a folder of script, map bitmaps, window layouts, textures and 3D models. The game ships no test runner for them and no API for reading a campaign. A script can parse, name an existing country and still do nothing when the player presses the button. An agent that sees only the text files cannot tell.

This kit gives the agent its instructions, checks and reference pages. Two loops show it the result:

- **Offline.** [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) checks the source and draws maps, focus trees (a country's branching list of goals) and windows without starting the game.
- **Live.** [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) runs the game with the mod, acts through player input and returns a report with the log line, the screenshot and the game date.

<picture>
  <source media="(max-width: 900px) and (prefers-color-scheme: dark)" srcset="docs/images/architecture/architecture-phone-dark.svg">
  <source media="(max-width: 900px)" srcset="docs/images/architecture/architecture-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/architecture/architecture-dark.svg">
  <img width="100%" src="docs/images/architecture/architecture-light.svg" alt="A modder describes a mod to a coding agent. In the offline loop the agent checks and renders the mod folder through HOI4 Agent Tools. In the live loop Hearts of Iron IV loads the mod, and HOI4 Live Tools plays it and returns a report to the agent. Content tools add art and models, and HOI4 Agentic Setup installs the kit and registers the MCP servers.">
</picture>

[How the workflow works](https://hoi4factory.app/blog/how-the-modding-workflow-works/) follows one mod through both loops. The kit is open source under the [Apache License 2.0](LICENSE).

## Who uses it

Numbers for the kit and the tools it works with, read on 31 December 2026.

- [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup/releases), which installs this kit: 2,351 installer downloads since 13 October, without update checks.
- [`hoi4-agent-tools` on npm](https://www.npmjs.com/package/hoi4-agent-tools): 8,022 downloads from 1 to 30 December. npm counts automated installs too.
- [patis-hoi4-agora-addon](https://github.com/negabols1-cyber/patis-hoi4-agora-addon), a mod with a 170-focus tree for Syria, keeps the kit's skills and agents in its repository.
- [Shelter](https://github.com/IT-Shelter-Labs/shelter), a voice assistant for Windows, Linux and Android, can connect to HOI4 through [Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools).
- [HOI_BattleOfAgents](https://github.com/Jianqu0817/HOI_BattleOfAgents) lets language models play countries against each other. It checks its Windows controls with a pinned version of [Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools).

## Built with these tools

[ZIN](https://hoi4factory.app/wiki/zin) is a fantasy total conversion in development. Agents build it with this kit, and [How ZIN is built](https://hoi4factory.app/blog/how-zin-is-built) shows the work. [Chaos Redux](https://hoi4factory.app/wiki/chaos-redux) adds its own units and windows to the game.

<table>
  <tr>
    <td colspan="2"><img width="100%" src="https://hoi4factory.app/img/workshop/zin-tree.gif" alt="Scrolling through the focus tree of Aenor in the game"><br>The focus tree of Aenor, in the game.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built/ridge.mp4"><img width="100%" src="docs/media/gallery/zin-mountains.webp" alt="A snowy mountain wall between forests on the map of ZIN"></a><br>Mountains on the map of ZIN. <a href="https://hoi4factory.app/blog/how-zin-is-built/ridge.mp4">Watch the flight</a>.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built/storm.mp4"><img width="100%" src="https://hoi4factory.app/blog/how-zin-is-built/storm.jpg" alt="Lightning strikes beside a walled city in ZIN"></a><br>Lightning hits the land. <a href="https://hoi4factory.app/blog/how-zin-is-built/storm.mp4">Watch the storm</a>.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built"><img width="100%" src="https://hoi4factory.app/blog/how-zin-is-built/realm.webp" alt="The realm picker of ZIN with a row of rulers over a harbour at sunset"></a><br>Choosing a realm.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/wiki/zin"><img width="100%" src="docs/media/gallery/zin-comic.webp" alt="A painted comic panel of a walled island city with bridges and sailing ships"></a><br>A painted comic panel of Aenor.</td>
  </tr>
  <tr>
    <td colspan="2"><a href="https://hoi4factory.app/wiki/zin/heroes"><img width="100%" src="docs/media/gallery/zin-heroes.webp" alt="The Hall of Heroes window open over the campaign map"></a><br>The Hall of Heroes.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built"><img width="100%" src="docs/media/gallery/zin-rune-table.webp" alt="The Rune Table of ZIN with signs around a sword"></a><br>The Rune Table, a preview made from the window files.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/wiki/chaos-redux"><img width="100%" src="docs/media/gallery/chaos-meter.webp" alt="The Chaos Meter window of Chaos Redux listing what changed the world"></a><br>The Chaos Meter of <a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>.</td>
  </tr>
</table>

## 3D units and animation

Models made for [Hearts of Iron IV](docs/3d-units.md), from infantry to ships. Pictures on the game map show the unit in the game. **Render** marks a picture of the model on its own.

<table>
  <tr><th colspan="2">Creatures</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/zin-giant.webp" alt="Giant in the game"><br><b>Giant</b><br><a href="https://hoi4factory.app/wiki/zin">ZIN</a>. A fish for a club.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/rat-brutes.webp" alt="Rat brutes in the game"><br><b>Rat brutes</b><br><a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>. Fighters of the Rat Nation.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/undead.webp" alt="Undead in the game"><br><b>Undead</b><br><a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>. From the Zombie Apocalypse scenario.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/dragon.webp" alt="Dragon, rendered model"><br><b>Dragon</b> <sub>Render</sub><br>In flight, wings spread.</td>
  </tr>
  <tr><th colspan="2">Infantry and riders</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/clone-infantry.webp" alt="Clone infantry in the game"><br><b>Clone infantry</b><br><a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>. A rifleman of the clone army.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/assassin.webp" alt="Assassin in the game"><br><b>Assassin</b><br><a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>. A gunman of the Assassin Network.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/chaos-battalion.webp" alt="Chaos assault battalion in the game"><br><b>Chaos assault battalion</b><br><a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>. Infantry with gas masks.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/zin-riders.webp" alt="Knight in the game"><br><b>Knight</b><br><a href="https://hoi4factory.app/wiki/zin">ZIN</a>. Armoured horse and rider.</td>
  </tr>
  <tr>
    <td colspan="2"><a href="docs/images/mounted/shot.mp4"><img width="100%" src="docs/images/mounted/shot.webp" alt="An elven archer draws and shoots from horseback, rendered model, shown at half speed"></a><br><b>Mounted archer</b> <sub>Render</sub><br>Draws and shoots from two angles, at half speed.</td>
  </tr>
  <tr><th colspan="2">Siege engines and guns</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/trebuchet.webp" alt="Trebuchet, rendered model"><br><b>Trebuchet</b> <sub>Render</sub><br>Throwing arm and counterweight.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/ballista.webp" alt="Ballista, rendered model"><br><b>Ballista</b> <sub>Render</sub><br>A giant crossbow on wheels.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/bombard.webp" alt="Bombard, rendered model"><br><b>Bombard</b> <sub>Render</sub><br>An early cannon.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/gun.webp" alt="Howitzer, rendered model"><br><b>Howitzer</b> <sub>Render</sub><br>Artillery with a gun shield.</td>
  </tr>
  <tr><th colspan="2">Tanks</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/tank.webp" alt="Heavy tank, rendered model"><br><b>Heavy tank</b> <sub>Render</sub><br>A second gun in the hull.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/light-tank.webp" alt="Light tank, rendered model"><br><b>Light tank</b> <sub>Render</sub><br>Small turret, riveted hull.</td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img width="50%" src="docs/media/gallery/bronze-tank.webp" alt="Bronze tank, rendered model"><br><b>Bronze tank</b> <sub>Render</sub><br>Blue panels and a domed turret.</td>
  </tr>
  <tr><th colspan="2">Aircraft and ships</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/bomber.webp" alt="Twin-engined bomber, rendered model"><br><b>Twin-engined bomber</b> <sub>Render</sub><br>Camouflage paint and two propellers.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/battleship.webp" alt="Battleship, rendered model"><br><b>Battleship</b> <sub>Render</sub><br>Gun turrets and a tall bridge.</td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img width="50%" src="docs/media/gallery/galley.webp" alt="Galley, rendered model"><br><b>Galley</b> <sub>Render</sub><br>Sail, shields and a carved prow.</td>
  </tr>
  <tr><th colspan="2">Buildings</th></tr>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/lighthouse.webp" alt="Lighthouse, rendered model"><br><b>Lighthouse</b> <sub>Render</sub><br>With the keeper's house.</td>
    <td width="50%" valign="top"><img width="100%" src="docs/media/gallery/bunker.webp" alt="Bunker, rendered model"><br><b>Bunker</b> <sub>Render</sub><br>Concrete, with two guns.</td>
  </tr>
</table>

The [3D workflow](docs/3d-setup.md) uses Tripo or Meshy to make the model, then Blender and [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools) to prepare the [unit for the game](docs/3d-units.md). [Desktop Setup](https://hoi4factory.app/downloads) offers it on Windows, Apple silicon Macs and Linux. The [3D reference](docs/3d-resources.md) covers the tools and examples.

## Get started

**[HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) is the recommended way to install the kit.** The desktop app puts the kit in your mod folder and connects the tools you choose to your coding client.

<p align="center">
  <a href="https://hoi4factory.app/downloads"><img width="49%" src="https://hoi4factory.app/img/getstarted/start.webp" alt="Create a mod or import an existing one in HOI4 Agentic Setup"> <img width="49%" src="https://hoi4factory.app/img/getstarted/ready.webp" alt="Setup complete, with Atlantis Rising ready to open in Codex"></a>
</p>

1. Choose **Create new mod** and describe your idea, or **Import existing mod** and pick its folder.
2. Select your coding client and the workflows you need. Check the project details and finish [Setup](https://github.com/hoopsmc/HOI4-Mod-Setup).
3. Open the mod in Claude Code, Codex, Cursor, GitHub Copilot or [another supported client](docs/runtimes.md).

After cloning a mod that uses the kit, open its folder in [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup): `.tools/` is not in Git, and the kit's hooks stay off until it is installed.

The [first-run guide](docs/first-run.md) covers requirements and how to check your installation. If Windows or macOS warns about the publisher, see the [first launch guide](https://github.com/hoopsmc/HOI4-Mod-Setup/blob/main/docs/RUN_ANYWAY.md).

## Inside your mod

<a href="https://hoi4factory.app/img/getstarted/identity.webp"><img align="right" width="36%" src="https://hoi4factory.app/img/getstarted/identity.webp" alt="Project details showing the mod folder, prefix and files Setup will create"></a>

[Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) records the mod’s name, script prefix and game folder in the project instructions. The kit includes [skills and specialist agents](docs/catalog.md) and a searchable copy of the HOI4 wiki in `hoi4_wiki/`. Its built-in checks in `.tools/` flag missing localisation keys, broken sprite references and missing textures.

[Desktop Setup](https://hoi4factory.app/downloads) connects the optional MCP tools you select to your coding client. **[HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools)** edits focus trees and events, previews maps and interfaces, and retrieves documentation and source examples. **[HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp)** creates icons, flags and event art. **[HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools)** lets the agent inspect the running game during playtests.

The [campaign design](.claude/skills/hoi4-new-mod/references/creative-brief.md) in `docs/mod/brief.md` defines the choices a player faces. Each [feature builder](.claude/agents/hoi4-feature-builder.md) uses that brief, a feature specification and shared IDs to connect scripts, effects and localisation. The [player wiki](.claude/skills/hoi4-mod-wiki/SKILL.md) documents how to unlock each choice and what happens next.

- **Countries.** National spirits, characters and decisions connect to events, technologies and focus rewards. Specialist agents check AI choices and localisation.
- **Maps.** Map previews show how new land, province boundaries and states fit into strategic regions before the game loads.
- **Interfaces.** Scripted windows combine controls, animated frames, icons and event pictures.
- **Debugging.** Script and save checks help trace conflicts with other mods and [reproduce issues in HOI4](.claude/skills/hoi4-live-playtest/references/setup.md).

<br clear="all">

See how the kit [remembers project preferences](docs/learning.md), check the [known limits](docs/known-limits.md) or [report an issue](https://github.com/hoopsmc/Agentic-HOI4-Modding/issues).

## HOI4 Factory tools

[Desktop Setup](https://hoi4factory.app/downloads) installs a pinned version of this kit.

| Tool | What it does and how to get it |
| --- | --- |
| [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) | Creates a mod or updates an existing project.<br>Get it: [Desktop app](#get-started) or [browser ZIP export](#other-ways-to-install-the-kit) |
| [Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding) | Gives a coding agent HOI4 tools, skills, specialist agents and an offline wiki.<br>Get it: [Desktop](https://hoi4factory.app/downloads) or [browser Setup](https://hoi4factory.app/setup/) |
| [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) | Edits and previews mod content, checks scripts and searches references.<br>Get it: [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp) | Makes icons, flags and event art in game formats.<br>Get it: [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Portraits for ComfyUI](https://github.com/hoopsmc/comfyui-hoi4-portraits) | Turns reference photos into painted leader portraits.<br>Get it: [Desktop Setup](https://hoi4factory.app/downloads) with ComfyUI or RunPod |
| [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools) | Imports, checks and exports models and animations.<br>Get it: [Desktop Setup](https://hoi4factory.app/downloads)’s [3D workflow](docs/3d-setup.md) or separate add-on |
| [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) | Lets an agent playtest a mod in the running game.<br>Get it: [Desktop Setup](https://hoi4factory.app/downloads) on Windows and macOS. Separate Linux reader |
| [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender) | Lets scripts react to battles and change terrain.<br>Get it: [Downloads and supported platforms](https://github.com/hoopsmc/hoi4-script-extender/releases/latest) |
| [HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator) | Explores faster simulation for playtests.<br>Experimental, no release yet |
| [ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot) | Answers questions about [Chaos Redux](https://hoi4factory.app/wiki/chaos-redux) and Factory tools in Discord.<br>Get it: Separate Discord bot |

The [Factory wiki](https://hoi4factory.app/wiki/tools) explains how the tools work together. On Intel Macs, [Desktop Setup](https://hoi4factory.app/downloads) omits [Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) and the [3D workflow](docs/3d-setup.md).

## Preview a mod before launching HOI4

[Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) renders these previews from mod files. On the left, the Harbor Republic focus tree grows from four focuses to eleven as branches are added. On the right, a sketch becomes an island in the Atlantic. The window below shows overlapping buttons before and after a layout correction, followed by two event previews.

<table>
  <tr>
    <td width="56%"><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-tree.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/focus-tree.gif" alt="The Harbor Republic focus tree grows branch by branch"></a></td>
    <td width="44%"><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-map.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/map.gif" alt="A new island takes shape in the Atlantic"></a><br><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-windows.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/windows.gif" alt="Buttons move apart in a window, followed by two event previews"></a></td>
  </tr>
</table>

## Scripted effects in the game

[HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender#what-a-mod-can-do) is a separate installation. Its [script reference](https://github.com/hoopsmc/hoi4-script-extender/blob/main/docs/ABILITIES.md) lists the battle events, state flags and global flags behind these recordings.

<table>
  <tr><th colspan="2">Battles and closed fronts</th></tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-war.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/war.webp" alt="Battle markers in Ethiopia"></a><br>A battle in Ethiopia turns a state red. Victory leaves ash.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-closed.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/closed.webp" alt="Frontline states change colour"></a><br>The script closes states along the front with <code>hse_closed</code> and marks them blue.</td>
  </tr>
  <tr><th colspan="2">Terrain and weather effects</th></tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-frost.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/frost.webp" alt="Winter in Italy"></a><br>Winter spreads south through Italy as the script sets <code>hse_ground_frost</code> in each state.</td>
    <td width="50%" valign="top"><a href="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/rome.webp"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/rome.webp" alt="Frost near Rome"></a><br>At city scale, frost covers the fields around Rome.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-burned.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/burned.webp" alt="Ash across Spain"></a><br>Burned ground spreads north across Spain, following hills and roads.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-london.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/london.webp" alt="Blackout in Britain"></a><br>A blackout spreads from London towards Wales as each state receives <code>hse_ground_dark</code>.</td>
  </tr>
  <tr><th colspan="2">State lighting and ultimatums</th></tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-two.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/two.webp" alt="Overlapping state lights"></a><br>Red light around Berlin meets blue light around Dresden.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-ultimatum.mp4"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/ultimatum.webp" alt="A crisis on the Rhine"></a><br>The two banks of the Rhine light up in opposing colours before an ultimatum arrives.</td>
  </tr>
  <tr><th colspan="2">Date display and game speed</th></tr>
  <tr>
    <td width="50%" valign="top"><a href="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/date.webp"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/date.webp" alt="Siege day counter"></a><br>A siege counter replaces the calendar date in the top bar, advancing from day 1 to day 2.</td>
    <td width="50%" valign="top"><a href="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/speed.webp"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/312ba999ac0f6e7058765f5b121562bc5c2c81d4/docs/images/speed.webp" alt="Game speed controls"></a><br>The script sets <code>hse_speed</code> to 2. The speed stays at 2 when the player presses the button.</td>
  </tr>
</table>

<p align="center">
  <a href="https://hoi4factory.app"><img src="https://hoi4factory.app/img/workshop/cards/website.gif" width="100%" alt="HOI4 Factory website · Tools, downloads and tutorials"></a>
</p>

<p align="center">
  <a href="https://docs.hoi4factory.app/agentic-hoi4-modding-kit/"><img src="https://hoi4factory.app/img/workshop/cards/docs.gif" width="100%" alt="Documentation for Agentic HOI4 Modding"></a>
</p>

<p align="center">
  <a href="https://discord.gg/rAXesGcT2t"><img width="100%" src="https://hoi4factory.app/img/workshop/cards/discord.gif" alt="Join the HOI4 Factory Discord"></a>
</p>

## Other ways to install the kit

[Desktop Setup](https://hoi4factory.app/downloads) can update, repair or remove the kit. The [browser edition](https://hoi4factory.app/setup/) exports a ZIP and leaves installation of optional tools to you. To install the kit yourself, download a [kit release](https://github.com/hoopsmc/Agentic-HOI4-Modding/releases/latest) and follow the [manual setup guide](docs/manual-setup.md).

## Repository layout

| Path | Contents |
| --- | --- |
| `.claude/` | The canonical skills, agents and settings (Claude Code) |
| `.codex/`, `AGENTS_template.md` | Codex |
| `.tools/clients/` | The files of every other client, which [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) installs at their real place |
| `.tools/` | Synchronizers, repository checks, the MCP bootstrap and the 3D pipeline |
| `hoi4_wiki/` | The offline HOI4 wiki |
| `docs/` | Guides and references |

Skills, agents and instructions are written once, for Claude Code. `sh .tools/py.sh .tools/sync/generators.py` regenerates every other client's copy ([details](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/.tools/sync/README.md)).

## License

[Apache License 2.0](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/LICENSE), the same as [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup). Third-party material keeps its own terms (see [NOTICE](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/NOTICE) and the [Super Events asset lineage](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/super_events/README.md)). Most `hoi4_wiki/` pages are adapted from the [Hearts of Iron IV Wiki](https://hoi4.paradoxwikis.com/Category:Modding) and its editors under CC BY-SA 3.0, and the kit's additions use the same license, except a page written new and marked Apache 2.0. `hoi4_wiki/SOURCES.json` lists each page's source page, revision and capture date, and `hoi4_wiki/LICENSE.txt` has the terms.
