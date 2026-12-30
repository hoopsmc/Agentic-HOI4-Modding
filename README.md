<p align="center">
  <img src="https://raw.githubusercontent.com/hoopsmc/Agentic-HOI4-Modding/main/docs/images/logo.png" width="96" height="96" alt="Agentic HOI4 Modding">
</p>

<h1 align="center">Agentic HOI4 Modding</h1>

<p align="center">
  Skills, specialist agents, an offline wiki and project instructions that let your coding agent build <em>Hearts of Iron IV</em> mods.
</p>

<p align="center">
  <a href="https://hoi4factory.app"><img src="https://hoi4factory.app/img/workshop/cards/website.gif" width="100%" alt="HOI4 Factory website · Tools, downloads and tutorials"></a>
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
  <a href="#get-started">Get started</a> ·
  <a href="#inside-your-mod">Inside your mod</a> ·
  <a href="#hoi4-factory-tools">HOI4 Factory tools</a> ·
  <a href="#preview-a-mod-before-launching-hoi4">Gallery</a><br>
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/catalog.md">Skills and agents</a> ·
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/manual-setup.md">Manual setup</a> ·
  <a href="https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/runtimes.md">Coding clients</a> ·
  <a href="https://hoi4factory.app/wiki/tools/modding-kit">Kit wiki</a>
</p>

## Get started

**HOI4 Agentic Setup is the recommended way to install the kit.** The desktop app puts the kit in your mod folder and connects the tools you choose to your coding client.

<p align="center">
  <a href="https://hoi4factory.app/downloads"><img width="49%" src="https://hoi4factory.app/img/getstarted/start.webp" alt="Create a mod or import an existing one in HOI4 Agentic Setup"> <img width="49%" src="https://hoi4factory.app/img/getstarted/ready.webp" alt="Setup complete, with Atlantis Rising ready to open in Codex"></a>
</p>

1. Choose **Create new mod** and describe your idea, or **Import existing mod** and pick its folder.
2. Select your coding client and the workflows you need. Check the project details and finish Setup.
3. Open the mod in Claude Code, Codex, Cursor, GitHub Copilot or [another supported client](docs/runtimes.md).

The [first-run guide](docs/first-run.md) covers requirements and how to check your installation. If Windows or macOS warns about the publisher, see the [first launch guide](https://github.com/hoopsmc/HOI4-Mod-Setup/blob/main/docs/RUN_ANYWAY.md).

## Inside your mod

<a href="https://hoi4factory.app/img/getstarted/identity.webp"><img align="right" width="36%" src="https://hoi4factory.app/img/getstarted/identity.webp" alt="Atlantis Rising project details showing the mod folder, prefix and files Setup will create"></a>

Setup records the mod’s name, script prefix and game folder in the project instructions. The Atlantis Rising example shows the folder, prefix and files before Setup creates them. The kit also installs [skills and specialist agents](docs/catalog.md) and a searchable copy of the HOI4 wiki in `hoi4_wiki/`.

The [campaign design](.claude/skills/hoi4-new-mod/references/creative-brief.md) in `docs/mod/brief.md` defines the choices a player faces. Each [feature builder](.claude/agents/hoi4-feature-builder.md) uses that brief, a feature specification and shared IDs to connect scripts, effects and localisation. The [player wiki](.claude/skills/hoi4-mod-wiki/SKILL.md) documents how to unlock each choice and what happens next.

- **Countries.** National spirits, characters and decisions connect to events, technologies and focus rewards. Specialist agents check AI choices and localisation.
- **Maps.** Map previews show how new land, province boundaries and states fit into strategic regions before the game loads.
- **Interfaces.** Scripted windows combine controls, animated frames, icons and event pictures.
- **Debugging.** Script and save checks help trace conflicts with other mods and [reproduce issues in HOI4](.claude/skills/hoi4-live-playtest/references/setup.md).

<br clear="all">

See how the kit [remembers project preferences](docs/learning.md), check the [known limits](docs/known-limits.md) or [report an issue](https://github.com/hoopsmc/Agentic-HOI4-Modding/issues).

## HOI4 Factory tools

Desktop Setup installs a pinned version of this kit. Choose companion tools during setup or download Script Extender separately.

| Tool | What it does | How to get it |
| --- | --- | --- |
| [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) | Creates a mod or updates an existing project. | [Desktop app](#get-started) or [browser ZIP export](#other-ways-to-install-the-kit) |
| [Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding) | Gives a coding agent HOI4 skills, specialist agents and an offline wiki. | Desktop or browser Setup |
| [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) | Checks scripts and previews focus trees, maps and interfaces. | Desktop Setup |
| [HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp) | Makes icons, flags and event art in game formats. | Desktop Setup |
| [HOI4 Portraits for ComfyUI](https://github.com/hoopsmc/comfyui-hoi4-portraits) | Turns reference photos into painted leader portraits. | Desktop Setup with ComfyUI or RunPod |
| [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools) | Imports, checks and exports models and animations. | Desktop Setup’s 3D workflow or separate add-on |
| [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) | Lets an agent playtest a mod in the running game. | Desktop Setup on Windows and macOS. Separate Linux reader |
| [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender) | Lets scripts react to battles and change terrain. | [Windows download](https://github.com/hoopsmc/hoi4-script-extender/releases/latest) |
| [HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator) | Explores faster simulation for playtests. | Experimental, no release yet |
| [ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot) | Answers questions about Chaos Redux and Factory tools in Discord. | Separate Discord bot |

The [Factory wiki](https://hoi4factory.app/wiki/tools) explains how the tools work together. On Intel Macs, Desktop Setup omits Agent Tools and the 3D workflow.

## Preview a mod before launching HOI4

[Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) renders these previews from mod files. On the left, the Harbor Republic focus tree grows from four focuses to eleven as branches are added. On the right, a sketch becomes an island in the Atlantic. The window below shows overlapping buttons before and after a layout correction, followed by two event previews.

<table>
  <tr>
    <td width="56%"><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-tree.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/focus-tree.gif" alt="The Harbor Republic focus tree grows branch by branch"></a></td>
    <td width="44%"><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-map.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/map.gif" alt="A new island takes shape in the Atlantic"></a><br><a href="https://hoi4factory.app/blog/hoi4-agent-tools/loop-windows.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/windows.gif" alt="Buttons move apart in a window, followed by two event previews"></a></td>
  </tr>
</table>

## Scripted effects in the game

With [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender#what-a-mod-can-do) installed separately on Windows, a mod can respond to a battle or change how a state looks.

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/e8334d11cf6cfefb37fb93758fbbdfc2459feb53/docs/images/volcanic-crater.png"><img width="100%" src="https://raw.githubusercontent.com/hoopsmc/hoi4-script-extender/e8334d11cf6cfefb37fb93758fbbdfc2459feb53/docs/images/volcanic-crater.png" alt="A glowing volcanic crater with streams of lava"></a><br>Lava flows down the slopes.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-two.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/extender-two.gif" alt="Two coloured glows on the map"></a><br>Berlin glows red and Dresden blue.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-war.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/extender-war.gif" alt="Battle effects in Ethiopia"></a><br>Battles turn states red in Ethiopia. Victory leaves ash.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-closed.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/extender-closed.gif" alt="Closing the front in Ethiopia"></a><br>The front turns blue as the script closes states.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-frost.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/extender-frost.gif" alt="Winter advances through Italy"></a><br>Frost spreads south from the Alps.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-burned.mp4"><img width="100%" src="https://hoi4factory.app/blog/hoi4-script-extender/loop-burned.jpg" alt="Ash spreads over Spain"></a><br>Burned ground spreads across Spain.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-london.mp4"><img width="100%" src="https://hoi4factory.app/blog/hoi4-script-extender/loop-london.jpg" alt="A blackout in Britain"></a><br>Darkness moves west from London.</td>
    <td width="50%" valign="top"><a href="https://hoi4factory.app/blog/hoi4-script-extender/loop-ultimatum.mp4"><img width="100%" src="https://hoi4factory.app/img/workshop/extender-ultimatum.gif" alt="Red and blue light on opposite banks of the Rhine"></a><br>The banks of the Rhine light up before an ultimatum.</td>
  </tr>
</table>

## 3D units from one picture

The dragon in this fantasy total conversion started as a single reference image. The same model takes two different skins. The dragon flies over the mountain wall shown in [this ridge-level view](https://hoi4factory.app/img/modding/ridge.mp4).

<table>
  <tr>
    <td width="50%"><img src="https://hoi4factory.app/img/modding/wings.webp" alt="Reference painting of the dragon with its wings spread"></td>
    <td width="50%"><img src="https://hoi4factory.app/img/modding/ochre.webp" alt="The dragon model with an ochre skin"><br><img src="https://hoi4factory.app/img/modding/ember.webp" alt="The same model with a black and ember-red skin"></td>
  </tr>
</table>

<p align="center">
  <a href="https://hoi4factory.app/img/modding/flight.mp4"><img width="100%" src="https://hoi4factory.app/img/modding/dragon-flight.gif" alt="The dragon banks above the mountain wall in Hearts of Iron IV"></a>
</p>

The [3D workflow](docs/3d-setup.md) uses Tripo or Meshy to make the model, then Blender to prepare the [unit for the game](docs/3d-units.md). Desktop Setup offers it on Windows, Apple silicon Macs and Linux. See the [3D reference](docs/3d-resources.md) for tools and examples.

<p align="center">
  <a href="https://docs.hoi4factory.app/agentic-hoi4-modding-kit/"><img src="https://hoi4factory.app/img/workshop/cards/docs.gif" width="100%" alt="Documentation for Agentic HOI4 Modding"></a>
</p>

<p align="center">
  <a href="https://discord.gg/rAXesGcT2t"><img width="100%" src="https://hoi4factory.app/img/workshop/cards/discord.gif" alt="Join the HOI4 Factory Discord"></a>
</p>

## Other ways to install the kit

Desktop Setup can update, repair or remove the kit. The [browser edition](https://hoi4factory.app/setup/) exports a ZIP and leaves tool installation to you. To install the kit yourself, download a [kit release](https://github.com/hoopsmc/Agentic-HOI4-Modding/releases/latest) and follow the [manual setup guide](docs/manual-setup.md).

## Repository layout

| Path | Contents |
| --- | --- |
| `.claude/` | The canonical skills, agents and settings (Claude Code) |
| `.codex/`, `AGENTS_template.md` | Codex |
| `.tools/clients/` | The files of every other client, which HOI4 Agentic Setup installs at their real place |
| `.tools/` | Synchronizers, repository checks, the MCP bootstrap and the 3D pipeline |
| `hoi4_wiki/` | The offline HOI4 wiki |
| `docs/` | Guides and references |

Skills, agents and instructions are written once, for Claude Code. `sh .tools/py.sh .tools/sync/generators.py` regenerates every other client's copy ([details](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/.tools/sync/README.md)).

## License

[Apache License 2.0](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/LICENSE), the same as HOI4 Agentic Setup. Third-party material keeps its own terms (see [NOTICE](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/NOTICE) and the [Super Events asset lineage](https://github.com/hoopsmc/Agentic-HOI4-Modding/blob/main/docs/super_events/README.md)). Most `hoi4_wiki/` pages are adapted from the [Hearts of Iron IV Wiki](https://hoi4.paradoxwikis.com/Category:Modding) and its editors under CC BY-SA 3.0, and the kit's additions use the same license. `hoi4_wiki/SOURCES.json` lists each page's source page, revision and capture date, and `hoi4_wiki/LICENSE.txt` has the terms.
