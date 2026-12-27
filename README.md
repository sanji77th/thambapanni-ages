<div align="center">

<img src="app/icon.png" width="112" alt="">

# තම්බපණ්ණි · Thambapanni Ages

**An open-source real-time strategy game about the history of Sri Lanka**

ලංකා ඉතිහාසය සෙල්ලම් කරන්න පුළුවන් මෙහෙයුම් විදියට

![Licence: MIT](https://img.shields.io/badge/licence-MIT-9a3d1f) ![Platform: Windows](https://img.shields.io/badge/platform-Windows-193540) ![Status: early version](https://img.shields.io/badge/status-early%20version-e7b45a)

[Play](#play) · [Clone and play](#clone-and-play) · [Make a mission](#make-a-mission) · [Contribute](CONTRIBUTING.md) · [සිංහල](README.si.md)

![Main menu](docs/images/menu.jpg)

</div>

A banished prince comes ashore on red sand with a handful of men and no way home. Find the survivors, build a camp, get through the first night, and follow the ones who walk into the forest and do not come back.

Every mission ends by separating three things: what the chronicle says, what archaeology shows, and what is there today.

| The Red Shore | Kuveni |
|---|---|
| ![A wrecked ship below a red headland](docs/images/red-shore.jpg) | ![Kuveni with her distaff by the pond](docs/images/kuveni.jpg) |

## What is in it

- **Mission 1, The Red Shore**: 15 story steps, from the storm to the meeting with Kuveni
- **Gathering, building and defence**: food, water and wood, six buildings, spearmen and archers
- **A dry-zone landscape**: red headland, lagoon, mangroves, palmyra, thorn scrub, spotted deer, leopards, crocodiles and wild elephants
- **Day, night and weather**, with fog of war
- **A museum** for the finds you make along the way
- **Missions as zip files**: add new ones from inside the game, no code needed

The game's text is in Sinhala. English and Tamil translations are very welcome.

## Play

Download the zip from this repository's **Releases** page, extract it, and open `Thambapanni-Ages.exe`. There is nothing to install and it works offline.

Windows may warn about an unknown publisher because the file is not signed. Only run copies you downloaded from this repository.

| Action | Control |
|---|---|
| Select | Left click, or drag a box |
| Move, gather, attack | Right click |
| Move the map | `W` `A` `S` `D`, arrows, or screen edge |
| Zoom, turn | Wheel, `Q` and `E` |
| Vijaya, idle people, armed people | `H`, `F`, `G` |
| Menu and save | `Esc` |

## Clone and play

You need [Git](https://git-scm.com) and [Node.js](https://nodejs.org) 22 or newer.

1. Press the green **Code** button on this page and copy the HTTPS address.
2. Open a terminal and run these, with that address in the first line:

```bash
git clone PASTE-THE-ADDRESS-HERE thambapanni-ages
cd thambapanni-ages/app
npm install
npm start
```

The game opens in its own window. The first `npm start` takes a while because it downloads Electron, which runs the game. After that it starts right away.

No Git? Choose **Code → Download ZIP**, extract it, open a terminal in the `app` folder and run the last two commands.

To get the latest version later, run `git pull` and then `npm install` again inside `app`.

Other commands, also inside `app`:

```bash
npm run check        # check the code and the missions
npm run pack:win     # build the Windows .exe into dist/
```

There is no build step: edit a file in `app/game` and start the game again.

## How it is put together

| File | What it does |
|---|---|
| `app/game/core.js` | Renderer, shared material, geometry parts, skeletons |
| `app/game/actors.js` | People, animals, buildings, ships |
| `app/game/world.js` | Terrain, sea, light, plants, path finding |
| `app/game/sim.js` | Rules, animal behaviour, story runner, saving |
| `app/game/missions.js` | Loads and checks mission files |
| `app/game/ui.js`, `game.js` | Menus, panels, input, main loop |
| `app/game/missions/` | The missions, as plain data |
| `tools/` | Scripts that generate the textures, models and mission 1 |

## Make a mission

A mission is one `mission.json` file inside a zip. It describes the land, the people, the goals and the dialogue. It is data only and is never run as code.

1. Try `docs/niyadi-meheyuma.zip` from the game's "මෙහෙයුමක් එකතු කරන්න" page.
2. Copy [`docs/sample-mission.json`](docs/sample-mission.json) and change it.
3. Read the [mission guide](docs/MISSION-GUIDE.md) (in Sinhala).

## Roadmap

- [x] Thambapanni 1: The Red Shore
- [ ] Thambapanni 2: Kuveni
- [ ] Thambapanni 3 to 5: Sirisavatthu, the first villages, Pandukabhaya
- [ ] English and Tamil text
- [ ] Anuradhapura, Polonnaruwa, Dambadeniya and Yapahuwa, Kotte, Sitawaka, Kandy

## About the history

Vijaya and Kuveni come from the chronicles, mainly the Mahavamsa, written many centuries after the events they describe. There is no direct archaeological evidence for them. The storm, the camp, the clothing and most of the dialogue are our invention. Corrections with a source are among the most useful contributions you can make.

## Licence and credits

The code, art, sound and story are under the [MIT licence](LICENSE). The game also includes [three.js](https://threejs.org) and [fflate](https://github.com/101arrowz/fflate) (MIT), and the Abhaya Libre and Noto Sans Sinhala fonts (SIL Open Font License). Their licences are in `app/licenses`.

The first version was made with the help of AI (Claude by Anthropic).
