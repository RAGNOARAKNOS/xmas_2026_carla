# Merry CBear Christmas 2026

![Merry CBear Christmas 2026](content/Images/bg_title.png)

An interactive, choose-your-own-adventure Christmas card made for Carla ("CBear"), built with StoryFlow Editor. It takes a few minutes to play. There are several paths, and every one of them ends at the Christmas festival.

## The story

Snow is falling on **Lebkuchendorf**, a little gingerbread village tucked between the pine trees, and tonight is its Christmas festival. The town's favourite tradition is sweet treat tapas under the lanterns, but every gingerbread heart, slice of stollen and cinnamon star has vanished. Carla goes to find out who took them, and there are three suspects:

| | Suspect | |
|---|---|---|
| <img src="content/Images/Farmer_joe.png" width="110"> | **Farmer Joe** | A grumpy farmer from the Midlands who would much rather play a game of Terraforming Mars |
| <img src="content/Images/bramble_cutout.png" width="110"> | **Bramble Bear** | A clumsy, kind-hearted teddy bear and paladin (Carla's D&D character), busy guarding the town and decorating the tree |
| <img src="content/Images/Xmas_mouse_cutout.png" width="110"> | **The Christmas Mouse** | A sneaky little mouse in a Santa hat who speaks in rhyming couplets, with the odd "squeak" and "cheese" |

<details>
<summary>Spoilers: who took the treats?</summary>

The Christmas Mouse did, but only to wrap them all up as a present for her favourite human, Carla. Carla shares them with the whole town (perhaps keeping one cinnamon star), and the card ends at the festival with a closing message.

</details>

## Playing it

The builds aren't in the repo (`build/` is ignored). Export them from StoryFlow Editor:

- **Desktop (Windows):** export the *Desktop App* format and run `Xmas2026.exe` from the exported folder. Copy the whole folder, not just the `.exe`. It starts fullscreen, F11 switches to a window, and clicking past the closing message closes it.
- **Web:** export the *HTML* format and open `index.html`, or put the folder on any static host. Browsers hold back sound until the first click, so the music starts once you begin.
- **Docker:** with the web build in `build/web`, the `Dockerfile` serves it with nginx:

  ```sh
  docker build -t xmas2026:1 -f Dockerfile build/web
  docker run --rm -p 8080:80 xmas2026:1     # then open http://localhost:8080/
  ```

## Editing it

Open `Xmas2026.storyflow` in StoryFlow Editor 2.0.

| Path | What it is |
|---|---|
| `concept.md` | The design document: characters, setting, story paths, decisions and the to-do list |
| `content/scripts/Script_Menu.sfe` | The whole story (the startup script) |
| `content/characters/` | The three characters and their portraits |
| `content/Images/` | Portraits, the cut-out portraits the game uses, and the five scene backgrounds |
| `content/Images/Visual Novel/` | The dialogue UI: StoryFlow's Library *Visual Novel* template, restyled in holly green, gold and red |
| `content/Audio/` | Five looping music tracks and twelve sound effects |
| `art_prompts.md` | The ChatGPT prompts used to make the backgrounds |
| `tools/synth_audio.py` | Generates every music track and sound effect |
| `project-icon.png` | The app icon, cut from the title card |
| `Dockerfile` | Serves the web build with nginx |

## How it was made

- **Story and design:** written up in `concept.md` and built in StoryFlow's script editor.
- **Art:** the scene backgrounds were generated with ChatGPT from the prompts in `art_prompts.md`. The mouse and Bramble portraits had their backgrounds removed so they stand over the scenes.
- **Music and sound:** synthesized in Python (numpy) by `tools/synth_audio.py`. The music is music-box arrangements of public-domain carols (*We Wish You a Merry Christmas*, *Jingle Bells*, *God Rest Ye Merry Gentlemen* and *Deck the Halls*), plus an original tiptoeing tune for the mouse. To regenerate them, run `python tools/synth_audio.py <output folder>` and copy the WAVs into `content/Audio/`.

## Credits

- StoryFlow Editor, and the *Visual Novel* dialogue template from its Library
- [Rubik](https://fonts.google.com/specimen/Rubik) font, under the SIL Open Font License (see `content/Images/Visual Novel/Fonts/Rubik-LICENSE.txt`)
- The carols are traditional and in the public domain
