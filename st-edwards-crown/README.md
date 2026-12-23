# St Edward's Crown - full-size printable replica kit

A 1:1 scale replica of St Edward's Crown, split into parts that fit a Bambu Lab P2S
(256 x 256 x 256 mm), slot together without tools, and have 350 flat-floored pockets
sized so the stones on the shopping list drop straight in and are glued. Print it in
plain plastic, paint it, then set the stones.

![Assembled crown](preview/crown_hero.png)

The purple cap in the pictures is only there to show the finished look. It is fabric
on the real crown and is not one of the printed parts.

## What is in this folder

| Path | What it is |
|---|---|
| `print/` | Four plate files (3MF) for Bambu Studio: the parts laid out on a 256 mm bed, with their walls, infill and layer height |
| `stl/` | The nine print-ready STL files (millimetres, already lying the right way up) |
| `jewel_schedule.md` | Shopping list of stones by shape, size and colour, with each pocket size |
| `preview/` | Pictures: assembled views, exploded view, dimensions, print orientation |
| `generate_crown.py` | The script that builds everything, if you want to change a size |

## Size

| | Real crown | This kit |
|---|---|---|
| Overall height, with ermine band | 30.2 cm | 302.0 mm |
| Length at the base | 24 cm | 240.1 mm |
| Gold frame height (band rim to top of cross) | about 273 mm, from the photo | 273.2 mm |
| Gold frame, side to side (across the arches) | about 221 mm, from the photo | 218.1 mm |
| Gold frame, front to back | not published | 268.2 mm |
| Band, side to side over the beads | about 161 mm, from the photo | 163 mm |
| Band height | about 40 mm, from the photo | 40.0 mm |
| Weight | 2.23 kg of gold | about 0.4 kg of plastic |

![Dimensions](preview/dimensions.png)

### How the size was worked out

- The two published figures are the overall height (30.2 cm) and the 24 cm base. Both are
  Royal Collection Trust figures that I found through search results; the RCT page
  itself would not load for me, so treat them as quoted rather than checked at source.
  Wikipedia gives 30 cm and 2.23 kg.
- Everything else was measured from the straight-on photograph on Wikimedia Commons,
  scaled so the photo's overall height equals 302 mm.
- The band is not round. It is modelled as a rounded oval, 156 mm wide and 206 mm front
  to back at the wall, which gives a perimeter of 606 mm and 87 beads per row at a 7 mm
  pitch. That matches the 16 jewel clusters counted round the band in photographs.
- The photograph shows the crown from the front only, so the front-to-back shape of the
  long arches is inferred from the side arches rather than measured.

## The parts

![Parts as they sit on the print bed](preview/print_orientation.png)

| File | Print | Size on the bed (mm) | Layer | Time | Filament |
|---|---|---|---|---|---|
| `00_jewel_test_coupon.stl` | 1, first | 122 x 24 x 3 | 0.20 | 15 min | 8 g |
| `01_coronet_x1.stl` | 1 | 167 x 217 x 106 | 0.16 | 10 h 34 min | 220 g |
| `02_arch_side_x2.stl` | 2 | 101 x 88 x 40 | 0.20 | 1 h 10 min each | 29 g each |
| `03_arch_front_back_x2.stl` | 2 | 126 x 88 x 40 | 0.20 | 1 h 17 min each | 33 g each |
| `04_arch_hub_x1.stl` | 1 | 41 x 41 x 4 | 0.20 | 9 min | 4 g |
| `05_monde_x1.stl` | 1 | 45 x 45 x 51 | 0.20 | 43 min | 18 g |
| `06_top_cross_half_x2.stl` | 2 | 66 x 72 x 7 | 0.20 | 19 min each | 7 g each |
| `07_pin_x1.stl` | 1 | 8 x 8 x 11 | 0.20 | 5 min | 1 g |
| `08_ermine_band_optional_x1.stl` | 1, optional | 192 x 240 x 35 | 0.20 | 4 h 12 min | 147 g |

Gold parts together: about 17 hours and 385 g. With the ermine band and the test
coupon: about 21.5 hours and 540 g, so one 1 kg spool is plenty.

Times and weights come from a test slice in PrusaSlicer with speeds set close to a
P1S's defaults. Bambu Studio with a P2S will give somewhat different numbers.

- **Coronet** - the band, four crosses pattee and four fleurs-de-lis in one piece, so
  there are no seams round the band.
- **Arches** - four half-arches. Each clips over the top of a cross and they meet in the
  middle.
- **Hub** - a small square plate with four pegs that locks the arch ends together.
- **Monde** - the ball, on its pedestal.
- **Top cross** - two identical flat halves glued back to back, so both faces have
  jewel pockets.
- **Pin** - a short dowel joining the monde to the hub.
- **Ermine band** - the white fur roll the crown sits on. Optional: print it, or make a
  soft one from faux fur (sizes below).
- **Test coupon** - one pocket of each of the nine stone sizes, in the order of the table
  under Jewels, for checking the fit of your stones before the long print.

## Print settings (Bambu Studio)

The quickest way is the plate files in `print/`. Each one opens in Bambu Studio as a full
bed with the parts the right way up and their walls, infill and layer height already set:

| Plate file | Holds |
|---|---|
| `plate-0_test-coupon_print-first.3mf` | the jewel test coupon, to print and try before anything else |
| `plate-1_coronet_monde_hub.3mf` | the coronet (0.16 mm layers), the monde and the arch hub |
| `plate-2_arches-x3_top-cross-half_pin_spare-coupon.3mf` | both side arches, one front/back arch, one top cross half, the pin and a second coupon |
| `plate-3_arch_top-cross-half.3mf` | the other front/back arch and the other top cross half |

The files do not choose the printer or the filament, and they leave supports alone, which
are off in Bambu Studio's standard settings. So pick your printer and your PLA, and check
that supports are off. They were checked piece by piece against the STL files and opened
in PrusaSlicer, but not in Bambu Studio itself. The ermine band is not on any plate.

To set a part up yourself from its STL instead, use these settings:

- **Material**: PLA is fine. Colour does not matter, since it gets primed.
- **Nozzle**: 0.4 mm.
- **Layer height**: 0.16 mm for the coronet, 0.20 mm for everything else.
- **Walls**: 3. **Infill**: 15 %. **Top layers**: 5. **Bottom layers**: 4.
- **Supports**: off, for every part.
- **Orientation**: leave each part as it loads. Do not use auto-orient.
- **Brim**: not needed. A 5 mm brim on the arches is a sensible extra if your bed is
  not gripping well, because they stand on a narrow edge.
- Centre the coronet and the ermine band on the plate. The ermine band is 240 mm long,
  which leaves 8 mm at each end.

Bambu Studio may flag overhangs on the coronet. They are the undersides of the beads and
the ceilings of the jewel pockets, which are short and print cleanly enough to paint.

## Jewels

Every pocket has a flat floor and is a little larger than its stone, so the stone drops in
onto a dot of glue. The pockets are 1.0 to 1.6 mm deep and the stones sit proud, like the
real settings. All the stones are **flat-back**: clear glass rhinestones for the small
"diamonds" and acrylic craft gems for the large coloured stones.

| Stone | Size as sold | Pocket (mm) | Need | Where |
|---|---|---|---|---|
| Clear flat-back rhinestone | 4 mm (SS16) | 4.5 round | 192 | band clusters, arch quatrefoils, fleurs-de-lis, monde belt (4), top cross arm tips |
| Round gem | 0.2 in (5.1 mm) | 5.5 round | 8 | monde belt at the front, back and sides (4), top cross side arms (4) |
| Clear flat-back rhinestone | 6.35 mm (SS30) | 7.0 round | 68 | arch quatrefoils, fleurs-de-lis, top cross top and bottom arms |
| Round gem | 0.31 in (7.9 mm) | 8.4 round | 4 | fleur-de-lis centres |
| Round gem | 0.39 in (9.9 mm) | 10.4 round | 2 | top cross centre, one each face |
| Square gem | 0.31 in (7.9 mm) | 8.4 x 8.4 | 48 | arms of the four crosses |
| Square gem | 0.47 in (11.9 mm) | 12.4 x 12.4 | 12 | band cluster centres (8), centres of the four crosses (4) |
| Rectangle gem | 0.4 x 0.55 in (10.2 x 14.0 mm) | 10.6 x 14.4 | 8 | band cluster centres |
| Oval gem | 0.38 x 0.54 in (9.7 x 13.7 mm) | 10.2 x 14.2 | 8 | large stones on the arches |
| **All stones** | | | **350** | |

- The rhinestones are the plain round foil-backed kind. Buy a few spares of both sizes.
- The 0.47 in squares, the rectangles and the ovals come from the mixed gem set with
  0.47 in rounds and squares. The 0.31 in squares and the 0.2 in, 0.31 in and 0.39 in
  rounds come from the mixed set with 0.39 in rounds.
- The eight 0.2 in rounds are the only small stones that are coloured. A 4 mm rhinestone
  can be glued in their pockets instead if you would sooner keep them clear.
- Mixed sets hold only so many of each shape. The crosses need 48 of the 0.31 in squares
  and the band and crosses need 12 of the 0.47 in squares, so count what one set holds
  before ordering and buy as many sets as it takes.
- The colour of every coloured stone is in `jewel_schedule.md` and below. Use the nearest
  colours your sets give you. Where a set runs short of a colour in one shape, keep the
  right colours at the front and use the nearest colour further round.

**Print the test coupon first.** Listing sizes are rounded and stones vary by a few tenths
of a millimetre. Drop each kind of stone into its coupon pocket. If any are tight, raise
`POCKET_EXTRA` in `generate_crown.py` (0.1 adds 0.2 mm to every pocket) or change that
stone's pocket size in the `STONES` table, and run the script again. Paint also takes up a
little room, so paint the coupon and try the stones again before you paint the crown.

### Where the colours go

![Where the gems go](preview/gem_guide.png)

The guide above shows every pocket, unrolled and seen from outside, with a letter for each
coloured stone. It is drawn from the generator's own stone table by `gem_guide.py`
(`preview/gem_guide.svg` is the same drawing as a vector file, for printing).

The colours follow the BBC's 3D model of the real crown (see Sources). The front of the
band was also checked against the photograph. The back and the sides come from the BBC
model alone.

The names stand for the colours in the mixed sets: ruby is red, amethyst is purple,
sapphire is blue, aqua is pale blue, topaz is yellow or amber, and emerald and green are
both greens. On the BBC model the 3rd, 8th and 15th band stones are a lighter, bluer
green, and all the other green stones are one deep green. If your sets give a teal, use
it for those three.

- **Band**: sixteen clusters, each a large centre stone ringed by eight 4 mm rhinestones.
  The odd-numbered centres are 0.47 in squares and the even-numbered ones are rectangles.
  Starting at the front and going round to your right as you face the crown:

  | 1 front | 2 | 3 | 4 | 5 wearer's left side | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|
  | emerald | aqua | green | pink | emerald | aqua | topaz | green |

  | 9 back | 10 | 11 | 12 | 13 wearer's right side | 14 | 15 | 16 |
  |---|---|---|---|---|---|---|---|
  | emerald | topaz | aqua | clear | ruby | pink | green | amethyst |

- **Crosses on the band**: a 0.47 in square in the centre and a row of three 0.31 in
  squares on each arm. The two outer stones of every row are aqua. The centre stone and
  the middle stone of each row differ from cross to cross, as on the real crown. Left and
  right are as you look at that cross from outside:

  | Cross | Centre | Top arm | Left arm | Right arm | Bottom arm |
  |---|---|---|---|---|---|
  | Front | aqua | ruby | ruby | ruby | sapphire |
  | Wearer's left side (on your right as you face the front) | green | green | amethyst | green | amethyst |
  | Back | aqua | sapphire | green | green | ruby |
  | Wearer's right side | amethyst | ruby | sapphire | green | sapphire |

  That makes 32 aqua, 5 ruby, 5 green, 4 sapphire and 2 amethyst of the 0.31 in squares,
  and 2 aqua, 1 green and 1 amethyst of the 0.47 in squares.
- **Fleurs-de-lis**: a 0.31 in round in the centre, with four 6.35 mm and eight 4 mm
  rhinestones on the petals and foot. The centre is sapphire on the fleur-de-lis at the
  front on the wearer's right (on your left as you face the front) and ruby on the other
  three.
- **Arches**: each half-arch has five clusters. Three are quatrefoils (a 4 mm rhinestone
  with four 6.35 mm ones round it) and two are ovals. The upper oval is emerald on every
  half-arch. The lower oval is emerald on the front arch, ruby on the wearer's left arch,
  amethyst on the back arch and emerald on the wearer's right arch.
- **Monde**: eight stones round the belt. The four that face the front, the back and the
  sides are 0.2 in rounds: ruby at the front and back, green at both sides. The four
  between them are 4 mm rhinestones.
- **Top cross**, each face: a clear 0.39 in round in the centre, a 6.35 mm rhinestone on
  the top and bottom arms, a 0.2 in round on each side arm and two 4 mm rhinestones at
  each arm tip. The side arm stones are both ruby on the front face. On the back face
  the one on the wearer's left arm is ruby and the one on the wearer's right arm is green.

What the stones bought could not match:

- The small amber stone near the top of each arch has no pocket.
- The odd coloured small stone on a fleur-de-lis petal stays a clear rhinestone, like
  every small stone apart from the eight 0.2 in rounds.
- Each pocket keeps the shape the kit was drawn with. Where the real stone is another
  shape, the colour is matched and the shape is not: some band stones are ovals, the
  upper arch stones are rectangles and two of the fleur-de-lis centres are squares.

The real crown has 444 stones, mostly pale aquamarines and white topazes with a few
strong colours, which is why most of the list is clear.

![Band and cross](preview/detail_band_and_cross.png)
![The four crosses on the band](preview/detail_four_crosses.png)
![Fleur-de-lis](preview/detail_fleur_de_lis.png)
![Arches, monde and top cross](preview/detail_arches_monde_cross.png)

## Assembly

![How the parts slot together](preview/assembly_diagram.png)

Dry-fit everything before gluing. Joints have 0.2 mm clearance per side.

1. **Coronet** - stand it on the table. The crosses at the two ends of the long axis are
   front and back, and the crosses on the flatter sides are left and right.
2. **Arches** - each half-arch has a slot at its foot. Push it down over the top arm of a
   cross: a lip hooks over the front edge and a tapered tongue slides down behind. The two
   shorter arches (`02`) go on the left and right crosses, the two longer ones (`03`) on
   the front and back crosses.
3. **Hub** - the four arch ends overlap in a pin-wheel at the centre, each with a small
   hole. Lower the hub on with its four pegs pointing down into those holes. That locks
   the arches square.
4. **Pin and monde** - push the pin into the hole in the middle of the hub and press the
   monde down over it.
5. **Top cross** - glue the two halves back to back. Two short offcuts of 1.75 mm
   filament in the small holes keep them lined up. The tab at the bottom goes into the
   slot in the top of the monde.
6. **Ermine band** (optional) - the crown sits on it. A lip on the ring fits inside the
   band.

Once the fit is right, glue with superglue or plastic cement for PLA. Paint before
gluing if you would like cleaner colour edges at the joints.

## Painting and finishing

1. Sand lightly where needed and spray with filler primer.
2. Gold all over the frame. A gloss black base under metallic gold gives the richest
   result.
3. The real settings are enamelled white and red. Picking out the raised mounts round
   the stones in white, with touches of red, adds a lot of realism.
4. Glue the stones in after painting: a small dot of glue in the pocket, then drop the
   stone in. Gel superglue works. Use very little, because the fumes from a large blob can
   leave a white haze on acrylic gems and gloss paint. Clear gem glue does not haze but
   grabs more slowly.
5. Ermine band, if you print it: white, with the fourteen raised tails painted black. For
   a soft band of faux fur, see the next section.
6. Cap: a dome of purple velvet inside the frame, stuffed or over a foam former, tucked
   down inside the band.

The two lower notches of each cross on the band are closed by a thin 0.6 mm web. It is
there so the side arms print without support. Paint it purple to read as the velvet
behind, or cut it out with a craft knife.

## A soft ermine band instead of the printed one

Skip `08_ermine_band_optional_x1.stl`. The frame and the test coupon then take about
390 g of filament.

The soft band is a white faux-fur scarf with black spots, about 85 cm x 10 cm, of the
kind sold as a fur collar. It is rolled up along its length so that it pads the rim, and
its own spots stand in for the ermine tails. Fabric glue and masking tape are all else it
needs.

1. **Roll it.** Lay the scarf fur side down. Roll one long edge in towards the other, fur
   outside, into a soft roll about 2 cm thick. Stop when a flat flap about 3 cm wide is
   left along the other edge.
2. **Fix the roll.** Run fabric glue along the seam where the roll meets the flap and pin
   it until it sets. A few big stitches do the same job.
3. **Wrap it.** With the velvet cap already in, stand the crown on the roll. The roll sits
   under the rim and the flap goes up inside the gold band, over the cap's edge. Start at
   the back, tape the flap in place as you go, and cut the scarf where the ends meet.
   About 64 cm is used. Snip only the backing, from behind, so the pile stays long.
4. **Try it on** with the tape still holding it. The fur should grip gently all round.
   - If it pinches at the temples, snip the flap away for a hand's width at each side.
   - If it is loose, fold the flap double.
   - If the crown sits too high, unroll the scarf a little to thin the roll.
5. **Glue it.** Peel the flap back a hand's width at a time, glue it to the inside of the
   band, and glue the two ends of the roll together. Brush the pile down so the bottom
   row of gold beads shows.

**Why it is rolled and not just folded in half.** Folded once, either both halves go up
inside the band or 5 cm of fur hangs below it. Two layers inside leave about 52 to 54 cm
round the inside once squashed flat, which is too tight for most heads. So one layer goes
inside and the rest is rolled up under the rim, where it is free to give.

**Fit.** The sizes below assume the scarf squashes to about 3.5 mm a layer and has a pile
about 2 cm long. Both are guesses until the scarf is in hand, which is why step 4 comes
before the glue.

| Round the inside | Opening | Distance round |
|---|---|---|
| Gold band alone | 148 x 198 mm | 58.1 cm |
| Flap and cap edge, pressed flat | 139 x 189 mm | 55.2 cm |
| Fur roll, pressed flat | 137 x 187 mm | 54.6 cm |
| Fur roll, pile standing | 119 x 169 mm | 49 cm |

A 54 cm (21.25 in) head falls between the last two rows, so the pile should hold it
without the roll being squashed hard. The band is longer and narrower than most heads, so
the sides are where it will feel tight first.

**Height.** On a table the rim stands about 22 mm up, so the crown is about 295 mm tall.
Lifted or worn, the pile hangs about 9 mm lower, which makes it about 305 mm overall,
against 302 mm for the real crown. Across the fur the base is about 20 x 25 cm. A roll of
fur squashes more than foam, so the table height is the least certain of these.

**Look.** The scarf has spots scattered all over it. Real ermine has a few evenly
spaced black tails, so this band reads as spotted fur rather than ermine. For a firmer,
rounder band, roll the scarf round a length of soft cord.

## Checks carried out

- Every STL is a single watertight solid and fits the P2S with room to spare.
- The assembled model was checked for clashes between parts: none beyond rounding error.
- Each part was sliced without supports and the toolpaths checked layer by layer for
  plastic starting in mid-air. Nothing reaches more than about 1.6 mm beyond the layer
  below, apart from the short bridge over the pin hole in the monde.
- Every jewel pocket was checked for at least 0.4 mm of plastic all round it.
- **Not done**: a physical test print, or a trial of real stones in the pockets. The
  pocket sizes come from the sizes the sellers list. Check the coupon with your stones and
  dry-fit the small parts before committing to the 10-hour coronet.

## Where it differs from the real crown

- 350 jewel pockets instead of 444 stones. The smallest stones and the enamel detail of
  the mounts are simplified so the pockets take standard craft-stone sizes.
- The stones are the sizes that could be bought, so some are smaller than true scale:
  the cross centres and the square band stones are 11.9 mm where true scale is about 16
  and 14 mm, the arch ovals are 9.7 x 13.7 mm where true scale is about 13 x 18 mm, and
  a few 5 mm places take 4 mm rhinestones. The mounts and the stone positions are still
  at true scale, so those stones have a wider gold rim round them.
- All the small stones but eight are clear, where the real crown mixes pale blue and
  white.
- The front and back arch shape is inferred, as noted above.
- The inside of the band is about 148 x 198 mm (143 x 193 mm with the printed ermine
  band fitted). With that band it is a display piece and sits on top of the head rather
  than down over it. The soft fur band above is the one to make if you want to wear it.
- The velvet cap is not a printed part.

## Changing the design

```
pip install manifold3d numpy
python3 generate_crown.py
```

This rewrites `stl/`, `preview/report.json` and `jewel_schedule.md` in a few seconds.
The main dimensions are constants at the top of the script: `POCKET_EXTRA` for stone fit,
`CLR` for joint fit, `AX` and `AY` for the band size. Stone and pocket sizes are in the
`STONES` table.

## Sources

- [St Edward's Crown - Wikipedia](https://en.wikipedia.org/wiki/St_Edward%27s_Crown)
- [St Edward's Crown - Royal Collection Trust, RCIN 31700](https://www.rct.uk/collection/31700)
- [Saint Edward's Crown photograph - Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Saint_Edward%27s_Crown.jpg)
- [St Edward's Crown in 3D - BBC News](https://www.bbc.co.uk/news/resources/idt-5136bea2-40b8-45bf-83be-e06babcbc2bf),
  used for the stone colours. Its light blue stones are taken as sapphire here.
