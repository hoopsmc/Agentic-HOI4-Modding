<p align="center">
  <img src="https://raw.githubusercontent.com/hoopsmc/Agentic-HOI4-Modding/main/docs/images/logo.png" width="96" height="96" alt="Agentic HOI4 Modding">
</p>

<h1 align="center">Agentic HOI4 Modding</h1>

<p align="center">
  Tools, skills, specialist agents, an <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/tree/main/hoi4_wiki">offline wiki</a> and project instructions that let your coding agent build <em>Hearts of Iron IV</em> mods.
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

## Built with these tools

[ZIN](https://hoi4factory.app/wiki/zin) is a fantasy total conversion in development. Agents build it with this kit, and [How ZIN is built](https://hoi4factory.app/blog/how-zin-is-built) shows the work. [Chaos Redux](https://hoi4factory.app/wiki/chaos-redux) adds its own units and windows to the game.

<table>
  <tr>
    <td width="50%" valign="top"><img width="100%" src="https://hoi4factory.app/img/workshop/zin-map.gif" alt="The camera crosses the mountains, coasts and cities of the ZIN map"><br>The map of ZIN in the game. A <a href="https://hoi4factory.app/blog/how-zin-is-built/ridge.mp4">second flight</a> follows the mountain wall.</td>
    <td width="50%" valign="top"><img width="100%" src="https://hoi4factory.app/img/workshop/zin-tree.gif" alt="Scrolling through the focus tree of Aenor in the game"><br>The focus tree of Aenor, in the game.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built/storm.mp4"><img width="100%" src="https://hoi4factory.app/blog/how-zin-is-built/storm.jpg" alt="Lightning strikes beside a walled city in ZIN"></a><br>Lightning hits the land. <a href="https://hoi4factory.app/blog/how-zin-is-built/storm.mp4">Watch the storm</a>.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built"><img width="100%" src="https://hoi4factory.app/blog/how-zin-is-built/realm.webp" alt="The realm picker of ZIN with a row of rulers over a harbour at sunset"></a><br>Choosing a realm.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/wiki/zin/heroes"><img width="100%" src="docs/media/gallery/zin-heroes.webp" alt="The Hall of Heroes window open over the campaign map"></a><br>The Hall of Heroes.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/wiki/zin"><img width="100%" src="docs/media/gallery/zin-comic.webp" alt="A painted comic panel of a walled island city with bridges and sailing ships"></a><br>A painted comic panel of Aenor.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/how-zin-is-built"><img width="100%" src="https://hoi4factory.app/blog/how-zin-is-built/battle.webp" alt="Armies and commanders along a front in ZIN"></a><br>A front with its armies and commanders.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/wiki/chaos-redux"><img width="100%" src="docs/media/gallery/chaos-meter.webp" alt="The Chaos Meter window of Chaos Redux listing what changed the world"></a><br>The Chaos Meter of <a href="https://hoi4factory.app/wiki/chaos-redux">Chaos Redux</a>.</td>
  </tr>
</table>

## 3D units and animation

Models made for [Hearts of Iron IV](docs/3d-units.md), from infantry to ships. Pictures on the game map show the unit in the game. **Render** marks a picture of the model on its own.

<table>
  <tr><th colspan="3">Creatures and giants</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/zin-giant.webp" alt="Giant in the game"><br><b>Giant</b><br>ZIN. It walks with a fish for a club.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/war-brood.webp" alt="War-Brood in the game"><br><b>War-Brood</b><br>Chaos Redux. A plated beast on all fours.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/rat-brutes.webp" alt="Rat brutes in the game"><br><b>Rat brutes</b><br>Chaos Redux. Upright rats that claw.</td>
  </tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/xenobiological.webp" alt="Xeno walker in the game"><br><b>Xeno walker</b><br>Chaos Redux. Pale limbs and hooks.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/paleogenetic.webp" alt="Revived beast in the game"><br><b>Revived beast</b><br>Chaos Redux. Long arms that lash.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/forest-giants.webp" alt="Forest giants in the game"><br><b>Forest giants</b><br>Chaos Redux. Walking wood and leaves.</td>
  </tr>
  <tr><th colspan="3">Fantasy units</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/riverborn.webp" alt="Riverborn in the game"><br><b>Riverborn</b><br>Chaos Redux. Feathered spear fighters.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/stone-cohorts.webp" alt="Stone cohorts in the game"><br><b>Stone cohorts</b><br>Chaos Redux. Stone soldiers with halberds.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/dragon.webp" alt="Dragon, rendered model"><br><b>Dragon</b> <sub>Render</sub><br>Winged, on four legs.</td>
  </tr>
  <tr><th colspan="3">Infantry</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/portal-raider.webp" alt="Portal raiders in the game"><br><b>Portal raiders</b><br>Chaos Redux. Their guns fire light.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/robot.webp" alt="War robot in the game"><br><b>War robot</b><br>Chaos Redux. A walker with two guns.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/clone-infantry.webp" alt="Clone infantry in the game"><br><b>Clone infantry</b><br>Chaos Redux. Riflemen.</td>
  </tr>
  <tr><th colspan="3">Mounted units</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/zin-riders.webp" alt="Knight in the game"><br><b>Knight</b><br>ZIN. Armoured horse and lance.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/lancer.webp" alt="Lancer, rendered model"><br><b>Lancer</b> <sub>Render</sub><br>Rider and horse at a walk.</td>
    <td></td>
  </tr>
  <tr>
    <td colspan="3"><a href="docs/images/mounted/shot.mp4"><img width="100%" src="docs/images/mounted/shot.webp" alt="An elven archer draws and shoots from horseback, rendered model, shown at half speed"></a><br><b>Mounted archer</b> <sub>Render</sub><br>Draws and shoots from two angles, at half speed.</td>
  </tr>
  <tr><th colspan="3">Buildings and landmarks</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/zin-tower.webp" alt="Dark tower in the game"><br><b>Dark tower</b><br>ZIN. A robed colossus on the coast.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/fort.webp" alt="Factory, fort and lighthouse, rendered model"><br><b>Fort and lights</b> <sub>Render</sub><br>A factory, a fort, a lighthouse.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/monument.webp" alt="Monument, rendered model"><br><b>Monument</b> <sub>Render</sub><br>An obelisk guarded by lions.</td>
  </tr>
  <tr><th colspan="3">Siege engines</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/trebuchet.webp" alt="Trebuchet, rendered model"><br><b>Trebuchet</b> <sub>Render</sub><br>Throws stones.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/ballista.webp" alt="Ballista, rendered model"><br><b>Ballista</b> <sub>Render</sub><br>A giant crossbow on wheels.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/bombard.webp" alt="Bombard, rendered model"><br><b>Bombard</b> <sub>Render</sub><br>An early cannon.</td>
  </tr>
  <tr><th colspan="3">Tanks and guns</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/tank.webp" alt="Heavy tank, rendered model"><br><b>Heavy tank</b> <sub>Render</sub><br>Several turrets.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/light-tank.webp" alt="Light tank, rendered model"><br><b>Light tank</b> <sub>Render</sub><br>Tracks, turret and gun.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/gun.webp" alt="Field gun, rendered model"><br><b>Field gun</b> <sub>Render</sub><br>Artillery on a split carriage.</td>
  </tr>
  <tr><th colspan="3">Aircraft</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/bombers.webp" alt="Bombers, rendered model"><br><b>Bombers</b> <sub>Render</sub><br>Twin engines in formation.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/fighters.webp" alt="Fighters, rendered model"><br><b>Fighters</b> <sub>Render</sub><br>Single engine, spinning propellers.</td>
    <td></td>
  </tr>
  <tr><th colspan="3">Ships</th></tr>
  <tr>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/battleship.webp" alt="Battleship, rendered model"><br><b>Battleship</b> <sub>Render</sub><br>Turrets and a tall mast.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/warship.webp" alt="Warship, rendered model"><br><b>Warship</b> <sub>Render</sub><br>A smaller escort.</td>
    <td width="33%" valign="top"><img width="100%" src="docs/media/gallery/galley.webp" alt="Galley, rendered model"><br><b>Galley</b> <sub>Render</sub><br>Sail, shields and a carved prow.</td>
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

| Tool | What it does | How to get it |
| --- | --- | --- |
| [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) | Creates a mod or updates an existing project. | [Desktop app](#get-started) or [browser ZIP export](#other-ways-to-install-the-kit) |
| [Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding) | Gives a coding agent HOI4 tools, skills, specialist agents and an offline wiki. | [Desktop](https://hoi4factory.app/downloads) or [browser Setup](https://hoi4factory.app/setup/) |
| [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) | Edits and previews mod content, checks scripts and searches references. | [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp) | Makes icons, flags and event art in game formats. | [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Portraits for ComfyUI](https://github.com/hoopsmc/comfyui-hoi4-portraits) | Turns reference photos into painted leader portraits. | [Desktop Setup](https://hoi4factory.app/downloads) with ComfyUI or RunPod |
| [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools) | Imports, checks and exports models and animations. | [Desktop Setup](https://hoi4factory.app/downloads)’s [3D workflow](docs/3d-setup.md) or separate add-on |
| [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) | Lets an agent playtest a mod in the running game. | [Desktop Setup](https://hoi4factory.app/downloads) on Windows and macOS. Separate Linux reader |
| [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender) | Lets scripts react to battles and change terrain. | [Downloads and supported platforms](https://github.com/hoopsmc/hoi4-script-extender/releases/latest) |
| [HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator) | Explores faster simulation for playtests. | Experimental, no release yet |
| [ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot) | Answers questions about [Chaos Redux](https://hoi4factory.app/wiki/chaos-redux) and Factory tools in Discord. | Separate Discord bot |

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

[Apache License 2.0](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/LICENSE), the same as [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup). Third-party material keeps its own terms (see [NOTICE](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/NOTICE) and the [Super Events asset lineage](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/super_events/README.md)). Most `hoi4_wiki/` pages are adapted from the [Hearts of Iron IV Wiki](https://hoi4.paradoxwikis.com/Category:Modding) and its editors under CC BY-SA 3.0, and the kit's additions use the same license. `hoi4_wiki/SOURCES.json` lists each page's source page, revision and capture date, and `hoi4_wiki/LICENSE.txt` has the terms.
