# Art prompts for ChatGPT

Background art for "Merry CBear Christmas 2026". Written by Claude on 2026-12-21 from concept.md.

## How to use
1. Open a new ChatGPT chat. Attach `content/Images/Xmas_mouse.png` and `content/Images/Title.png`, and send the **Style setup** message.
2. Send pictures 1 to 5 one at a time in that same chat, so the style stays consistent.
3. If a picture comes back with writing in it, an extra character or a misspelt logo, say what to fix, for example "Same picture, but take the writing off the sign".
4. Save each picture under the file name given, and put it in `content/Images`, or tell Claude where it downloaded.

ChatGPT makes landscape pictures at 1536×1024. The game screen is wider (16:9), so a thin strip is cut off the top and bottom. The prompts keep details away from those edges.

## Style setup

```text
I'm making a cute interactive Christmas card game for my wife, and I need a set of matching background illustrations. For everything I ask for in this chat, please use the style of the two attached images (a Christmas mouse and a game logo): bright, colourful cartoon illustration with clean, bold dark-brown outlines, simple rounded shapes, flat bright colours with soft gentle shading, and a cosy, cute, children's-picture-book feel. Palette: candy-apple red, holly green, warm gold, snowy white and gingerbread brown, with soft blue shadows in the snow.

Every picture is a background for a visual-novel-style game, so for all of them:
- landscape (wide) format
- a character picture will stand in the bottom centre and a text box will cover the bottom third, so keep the bottom third simple and put the most interesting details in the upper two-thirds and towards the left and right sides
- the top and bottom edges will be cropped slightly, so keep nothing important close to them
- no people or characters, and no words, letters or writing anywhere (signs use pictures instead)

The setting is Lebkuchendorf, a little fictional German village tucked between snowy pine trees and decorated for its Christmas festival. It has half-timbered houses mixed with houses made of gingerbread, thick white icing on the roofs, and candy-cane and gumdrop trims. It has Lapland touches such as cosy wooden huts, red-and-white Nordic patterns and reindeer-antler decorations, and lots of Christmas trees, baubles, lanterns and twinkling lights.

Reply "Ready" and wait for my first picture.
```

## Picture 1: title screen → save as `bg_title.png`
Shown with the opening message and again with the closing message.

```text
Picture 1: the title screen. Recreate the attached logo, the Christmas tree badge with the words "Merry CBear Christmas 2026", exactly as it is, with the same lettering and spelling. Place it in the upper centre of a wide landscape scene, filling roughly the area between 12% and 58% of the picture's height, without its white background. Behind the logo, show a deep blue starry night sky over Lebkuchendorf, with gently falling snowflakes and strings of glowing fairy lights draped across the two top corners. Below the logo, keep the scene calm: soft snowy hills, with a row of tiny distant gingerbread rooftops and warm glowing windows near the bottom.
```

## Picture 2: the town square at dusk → save as `bg_square.png`
Used for the town intro, the square where Carla picks who to visit, and Bramble's scene at the great tree.

```text
Picture 2: the town square of Lebkuchendorf at dusk (blue hour), on the evening of the festival, with the first lanterns just lit. Half-timbered and gingerbread houses with snowy iced roofs ring a snowy cobbled square, and strings of paper lanterns and Christmas lights criss-cross overhead. On the left stands a very tall Christmas tree hung with red and gold baubles. A tall wooden ladder leans against it, an open box of spare baubles sits at its foot, and there is no star on top yet. Across the right side and the front, long wooden festival tables with white tablecloths are set with empty plates, empty cake stands and empty treat bowls, clearly waiting for food that isn't there. A little lane runs off between the houses in the centre background. Magical and cosy, with a hint of mystery about the empty tables.
```

## Picture 3: Farmer Joe's barn → save as `bg_barn.png`

```text
Picture 3: inside a cosy old English farm barn on a snowy winter evening, at the edge of Lebkuchendorf. There is warm golden lantern light, rough wooden beams with just a few sprigs of holly (the farmer is a bit of a grump about decorations), and stacked hay bales. On a big hay bale on the left, a science-fiction board game is set up mid-game: a round board showing a red planet covered in a hexagon grid, a few green and blue hexagon tiles on it, little coloured cubes, a fanned hand of cards and a score pad. Two upturned buckets serve as seats. On the right, the big barn door stands open onto the snowy farmyard at night, with snow falling. Just outside the door, a line of tiny mouse footprints, a few crumbs and a curl of red ribbon lead across the snow towards the village lights in the distance. The only living things are two fluffy cartoon sheep peering over a wooden pen at the far right.
```

## Picture 4: the Christmas Mouse's door → save as `bg_mousehole.png`

```text
Picture 4: a low, mouse's-eye view of the bottom of the village bakery's wall on a snowy evening. The wall is made of gingerbread and decorated with white icing swirls. Above, a frosted bakery window glows warmly, and a wrought-iron bakery sign shaped like a pretzel hangs near the top edge. In the right third of the picture, at the base of the wall, is a tiny arched red door about the size of a teacup. It has a brass knob, a tiny doormat, a little lantern beside it and a wreath no bigger than a biscuit. Scraps of red and gold wrapping paper and curls of ribbon poke out from under the door, and a trail of crumbs, glitter and curly ribbon winds across the snow towards the viewer. Cosy and secret, as if someone has been very busy wrapping presents.
```

## Picture 5: the festival at night → save as `bg_festival.png`
If you send this in a new chat, also attach `bg_square.png`.

```text
Picture 5: the same town square as picture 2, from the same viewpoint, later at night with the Christmas festival in full swing. The great tree on the left glows with lights and has a golden star on top, the ladder has gone, and the lanterns and Christmas lights overhead glow warmly. The long tables are piled high with sweet treat tapas: gingerbread hearts, cinnamon stars, slices of stollen, candy canes, iced biscuits, little cakes and steaming mugs of hot chocolate. One table holds a huge opened present, with red and gold wrapping paper and ribbons spilling across it. Gentle snow is falling. Warm, joyful and magical.
```
