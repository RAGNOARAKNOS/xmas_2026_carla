# outline
I would like to make my wife a lovely and cute, interactive choose your own adventure Christmas card for this year.  The intention of the card is to have an upbeat, cute narrative that ends with a meaningful Christmas message from myself involving several key characters, which I will define later in this document.  Ideally this application slash Christmas card should only be a few pages, a few decisions with some interesting flavour text, with minimal gameplay mechanics and looping, but multiple paths through which you can progress the story.  I would like the language and the art to be colorful and Christmassy, utilizing bright colours, simple line drawings, and cartoony effects

The name of the game is "Merry CBear Christmas 2026"

# characters 
## the player "carla"
The intended player is Carla my wife in the game she won't have an avatar, nor will she have any dialogue other than her responses to the choosing an adventure element of the dialogue trees.
Carla is caring, kind, emotional and supportive, and her dialogue should reflect that. She's always looking to help people and be positive in support of Christmas, a holiday that she loves.  My nickname for Carla is "CBear".

## christmas mouse
The Christmas Mouse is a white little mouse that wears a Santa hat who is characterized by sneaking around and secretly eating treats and food without being detected by the townsfolk.  In this narrative the Christmas Mouse will be a girl and speak in a cute, upbeat tone.  This character should speak in rhyming cuplets as much as possible, and interject its speech with "squeak" and "cheese" irregularly.

the avatar for this character is in the Images folder, named "Xmas_mouse.png". The game uses "Xmas_mouse_cutout.png", a copy with the white background removed so she stands over the scenes (made by Claude on 2026-12-21; the original is unchanged).

## farmer joe
Joe is an english farmer from the midlands, he is cumugenly and grumpy, but always happy to play a game. 

the avatar for this character is in the Images folder, named "Farmer_joe.png"

## bramble bear
Bramble Bear is a stuffed teddy bear that has been brought to life.  Bramble is a paladin living by a knight's code of honour and protection.  Bramble is incredibly clumsy and naive, with a childlike mind, but is always willing to love, help, and investigate people who need assistance.  Bramble is Carla's Dungeons and Dragons character.

the avatar for this character is in the Images folder, named "bramble.jpeg". Keep the drawing as it is, even though its style differs from the other avatars. The game uses "bramble_cutout.png", a copy with the parchment background and ground shadow removed (requested on 2026-12-21; the original is unchanged).

# Setting
The game should be set in the fictitious cute town, which is about to undergo its Christmas festival.  The local tradition is to have a sweet treat tapas under the lanterns and Christmas lights.  The town should have the aesthetic of a traditional German village with very heavy lapland and Christmas theming, maybe even gingerbread structures, Christmas trees, baubles, and similar structures

# Game narrative

The opening page should introduce the game as Carla's Christmas card for this year and then have the game's logo presented on screen with my Christmas card text for Carla ("Lewis's XMAS Message" in this file) and a button that reads begin your adventure.

The second screen should introduce the player to the fact that the town is getting ready for christmas, but all the sweet treats are missing.  The screen should end on providing the player with the option to go speak to the three possible culprits, the Christmas mouse, Farmer Joe, or Bramble Bear

## The culprits
- The Christmas Mouse is the culprit, but the twist is she has stolen the treats to wrap them and give them as a gift to her favourite human, Carla.
- Farmer Joe didn't take them: he just wants to play games of Terraforming Mars with Carla.
- Bramble Bear didn't take them: Bramble was too busy defending the town and decorating the tree.

## Closing message
The game should end with a new closing message: "Enjoy the Snackies, see you next year!"

## Story paths (drafted by Claude on 2026-12-21, built in scripts/Script_Menu.sfe; edit freely)
The town is called Lebkuchendorf ("gingerbread village"), a name Claude suggested: change it if you like.
1. **Opening**: the card intro, then the logo with Lewis's XMAS message and "Begin your adventure".
2. **The town**: Lebkuchendorf gets ready for the festival, but the sweet treats are gone.
3. **The square**: Carla chooses who to visit. Joe and Bramble can each be visited once and lead back to the square, and the Christmas Mouse can be chosen at any time and leads to the ending.
   - **Joe's farm**: Joe grumbles that he didn't take them and talks Carla into a game of Terraforming Mars on the hay bales (plant a greenery or place an ocean). Carla wins, Joe claims he let her, and then he remembers a little white thing in a red hat dragging a sack, leaving a trail of crumbs, ribbon and cheese.
   - **The great tree**: Bramble is up a ladder, guarding the town and hanging baubles at the same time. Carla can ask straight away or hold the ladder first. Bramble swears on a knight's honour it wasn't Bramble (too busy fending off a very big pigeon), but saw someone small in a red hat with a sack of shiny parcels heading for the bakery, and saluted her.
   - **The mouse hole**: behind a tiny red door under the bakery. Carla asks about the treats or the sack, and the mouse confesses in rhyming couplets that she wrapped every treat as a present for her favourite human, Carla. Carla hugs her or opens the present.
4. **Sharing**: Carla shares the treats with the whole town (or shares them and keeps one cinnamon star).
5. **The festival**: everyone shares sweet treat tapas under the lanterns. Joe wants a game, Bramble guards the cake table, the mouse rhymes, and the card ends on the logo with the closing message.

## Places the story visits (backgrounds in content/Images: bg_square, bg_barn, bg_mousehole and bg_festival, plus bg_title for the opening and closing)
- The town square with the great Christmas tree, lanterns and empty tables (the town, the square and Bramble's scenes)
- Joe's farm: a snowy yard and a warm barn with Terraforming Mars set up on the hay bales
- The mouse hole: a tiny red door with a biscuit-sized wreath at the bottom of the gingerbread bakery wall, with crumbs and ribbon in the snow
- The festival: the same square at night, with the tables full of sweet treats under the lanterns and Christmas lights

## Lewis's XMAS message
"Dear Carla, I wish you a Merry Christmas and an adventurous new year! I love you with all my heart, and I hope that this weird Christmas card will entertain you and bring you some Christmas joy and maybe some snackies.  Lots of Love, LBear xoxoxo"

# todo list
Deadline: 25 December 2026

1. **Define the characters** (me)
   - [x] Carla, the player ("CBear")
   - [x] Christmas Mouse (avatar: content/Images/Xmas_mouse.png)
   - [x] Farmer Joe (avatar already in content/Images/Farmer_joe.png)
   - [x] Bramble Bear, replacing "Christmas Bear" (avatar: content/Images/bramble.jpeg)
2. **Write the narrative outline** in the Game narrative section (me)
   - [x] The events of the story in order, from the opening to the ending
     - [x] Opening page: card intro, logo, Lewis's XMAS message, "Begin your adventure" button
     - [x] Second screen: the town gets ready for Christmas, the sweet treats are missing, choose which culprit to talk to
     - [x] What happens when Carla talks to the Christmas Mouse, Farmer Joe and Bramble Bear (drafted by Claude: check it)
     - [x] Who really took the treats: the Christmas Mouse, as a gift for Carla
   - [x] The choices Carla makes and where each path leads (see Story paths)
   - [x] The closing Christmas message from me: "Enjoy the Snackies, see you next year!"
3. **Describe the locations** in the Setting section (me)
   - [x] The town: German village with Lapland and Christmas theming, sweet treat tapas under the lanterns
   - [x] Each place the story visits, with how it looks and feels (drafted by Claude in "Places the story visits": check it)
4. **Write the art-generation prompts** (Claude), using the character and location descriptions and the bright, simple line-drawing, cartoony style
   - [x] Character avatars: all three exist; the mouse and Bramble use cutout copies with their backgrounds removed, and Bramble's drawing stays as it is
   - [x] Location backgrounds: ChatGPT prompts for a title card and four scenes are in art_prompts.md
   - [x] Fonts and UI: dialogue box and choice buttons in Christmas colours (holly green, gold and red, Rubik font); the title screen gets bg_title.png from art_prompts.md
   - [x] Generate the five pictures in ChatGPT with art_prompts.md and drop them in content/Images (me)
5. **Build the game in StoryFlow** (Claude)
   - [x] Replace the 3-page test flow with the real story and characters (all routes tested: each ends on the closing message)
   - [x] Dialogue UI: the Library's Visual Novel template is the Startup UI (content/Images/Visual Novel), with Christmas styling and portraits raised so faces sit above the text box
   - [x] Add the location backgrounds to the story (and the updated XMAS message with "xoxoxo", 2026-12-21)
6. **Polish** (Claude, with my say-so)
   - [x] Music and sound effects (2026-12-21): made by Claude with tools/synth_audio.py, in content/Audio. Music: We Wish You a Merry Christmas (opening, the gift, the closing), Jingle Bells (town and square), God Rest Ye Merry Gentlemen (Joe's barn), an original tiptoe tune (the mouse's door) and Deck the Halls (festival). Sound effects: sleigh bells, the win fanfare, tile clack and ocean bloop, the bauble bounce, the star twinkle, the door knock, the squeak, sparkle, harp hug, unwrapping, and Bramble's "Huzzah!" fanfare. Channels: Music 60, SFX 90.
   - [ ] Listen to the music and sound effects and tell Claude what to change (me)
   - [ ] Finishing touches such as transitions and cartoony effects
7. **Test and deliver**
   - [x] Play every path and fix what's wrong (Claude): StoryFlow's explore plays every route, each ends on the closing message, with no problems; one full route was also checked by eye in Play
   - [x] Export a build Carla can play on Christmas Day (2026-12-22): Windows desktop build in build/desktop/Xmas2026 (run Xmas2026.exe; starts fullscreen, F11 toggles a window, clicking past the closing message closes it) and a web build in build/web (open index.html). Both use the app icon project-icon.png, cut from the title card.
   - [x] Try both builds before Christmas Day (me, 2026-12-22)
   - [x] Host the web build on the k8splay cluster at http://<pc>:666/xmas2026/ (2026-12-22): the image xmas2026:1 is built from this repo's Dockerfile and runs from k8splay's k8s/xmas2026/. To publish a new version: re-export the web build, run `docker build -t xmas2026:<next number> -f Dockerfile build/web`, set that tag in k8splay's k8s/xmas2026/deployment.yaml, then run `kubectl apply -k k8s` in k8splay.
   - [x] Add the `/xmas2026` custom location in Nginx Proxy Manager, forwarding to xmas2026.k8splay.svc.cluster.local port 80 (me, 2026-12-22; Claude checked the card through port 666)

