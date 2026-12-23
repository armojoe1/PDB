# St Edward's Crown - full-size printable replica kit

A 1:1 scale replica of St Edward's Crown, split into parts that fit a Bambu Lab P1S
(256 x 256 x 256 mm), slot together without tools, and have 350 flat-floored pockets
sized so the stones on the shopping list drop straight in and are glued. Print it in
plain plastic, paint it, then set the stones.

![Assembled crown](preview/crown_hero.png)

The purple cap in the pictures is only there to show the finished look. It is fabric
on the real crown and is not one of the printed parts.

## What is in this folder

| Path | What it is |
|---|---|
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
| `00_jewel_test_coupon.stl` | 1, first | 112 x 24 x 3 | 0.20 | 14 min | 7 g |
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

Times and weights come from a test slice in PrusaSlicer with speeds set close to the
P1S defaults. Bambu Studio will give somewhat different numbers.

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
- **Test coupon** - one pocket of each of the eight stone sizes, in the order of the table
  under Jewels, for checking the fit of your stones before the long print.

## Print settings (Bambu Studio)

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
| Clear flat-back rhinestone | 4 mm (SS16) | 4.5 round | 196 | band clusters, arch quatrefoils, fleurs-de-lis, monde belt, top cross arm tips |
| Clear flat-back rhinestone | 6.35 mm (SS30) | 7.0 round | 72 | arch quatrefoils, fleurs-de-lis, top cross arms |
| Round gem | 0.31 in (7.9 mm) | 8.4 round | 4 | fleur-de-lis centres |
| Round gem | 0.39 in (9.9 mm) | 10.4 round | 2 | top cross centre, one each face |
| Square gem | 0.31 in (7.9 mm) | 8.4 x 8.4 | 48 | arms of the four crosses |
| Square gem | 0.47 in (11.9 mm) | 12.4 x 12.4 | 12 | band cluster centres (8), centres of the four crosses (4) |
| Rectangle gem | 0.4 x 0.55 in (10.2 x 14.0 mm) | 10.6 x 14.4 | 8 | band cluster centres |
| Oval gem | 0.38 x 0.54 in (9.7 x 13.7 mm) | 10.2 x 14.2 | 8 | large stones on the arches |
| **All stones** | | | **350** | |

- The rhinestones are the plain round foil-backed kind. Buy a few spares of both sizes.
- The 0.47 in squares, the rectangles and the ovals come from the mixed gem set with
  0.47 in rounds and squares. The 0.31 in squares and the 0.31 in and 0.39 in rounds come
  from the mixed set with 0.39 in rounds.
- Mixed sets hold only so many of each shape. The crosses need 48 of the 0.31 in squares
  and the band and crosses need 12 of the 0.47 in squares, so count what one set holds
  before ordering and buy as many sets as it takes.
- Suggested colours for the large stones are in `jewel_schedule.md` and below. Use the
  nearest colours your sets give you.

**Print the test coupon first.** Listing sizes are rounded and stones vary by a few tenths
of a millimetre. Drop each kind of stone into its coupon pocket. If any are tight, raise
`POCKET_EXTRA` in `generate_crown.py` (0.1 adds 0.2 mm to every pocket) or change that
stone's pocket size in the `STONES` table, and run the script again. Paint also takes up a
little room, so paint the coupon and try the stones again before you paint the crown.

### Where the colours go

- **Band**: sixteen clusters, each a large centre stone ringed by eight 4 mm rhinestones.
  Square and rectangular centres alternate. Starting at the front and going round to your
  right as you face the crown: emerald, aqua, green, pink, sapphire, amethyst, emerald,
  topaz, ruby (back), aqua, green, topaz, sapphire, pink, green, amethyst.
- **Crosses on the band**: a 0.47 in aqua square in the centre. Each arm has a row of
  three 0.31 in squares: aqua, ruby, aqua on the top and side arms, and aqua, sapphire,
  aqua on the bottom arm.
- **Fleurs-de-lis**: a 0.31 in round in the centre (garnet on two, sapphire on the other
  two), with four 6.35 mm and eight 4 mm rhinestones on the petals and foot.
- **Arches**: each half-arch has five clusters. Three are quatrefoils (a 4 mm rhinestone
  with four 6.35 mm ones round it) and two are ovals: green lower and sapphire upper on
  the side arches, green lower and amethyst upper on the front and back arches.
- **Monde**: eight 4 mm rhinestones round the belt.
- **Top cross**, each face: a clear 0.39 in round in the centre, a 6.35 mm rhinestone on
  each arm and two 4 mm ones at each arm tip.

The real crown has 444 stones, mostly pale aquamarines and white topazes with a few
strong colours, which is why most of the list is clear.

![Band and cross](preview/detail_band_and_cross.png)
![Fleur-de-lis](preview/detail_fleur_de_lis.png)
![Arches, monde and top cross](preview/detail_arches_monde_cross.png)

## Assembly

![Exploded view](preview/exploded.png)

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
5. Ermine band: white, with the fourteen raised tails painted black. Or cover the ring in
   white faux fur and add black tufts.
6. Cap: a dome of purple velvet inside the frame, stuffed or over a foam former, tucked
   down inside the band.

The two lower notches of each cross on the band are closed by a thin 0.6 mm web. It is
there so the side arms print without support. Paint it purple to read as the velvet
behind, or cut it out with a craft knife.

## A soft ermine band instead of the printed one

Skip `08_ermine_band_optional_x1.stl`. The frame and the test coupon then take about
390 g of filament.

- **Fur**: white short-pile faux fur, a strip about 80 cm x 10 cm.
- **Core**: 20 mm soft foam cord (backer rod). About 62 cm is used, so buy 1 m.
- **Tails**: fourteen small tufts cut from a 10 cm square of black faux fur.
- **Making it**: sew the strip round the cord so its two long edges meet as a flap, join
  the ends at the back, and glue the tufts on with fabric glue.
- **Fitting**: the flap goes up inside the gold band and is glued there, and the band's
  rim rests on the roll.
- **Height**: with a 20 mm cord the crown stands about 295 mm tall, 7 mm under the real
  302 mm. How far fur and foam squash is a guess. A 25 mm cord with a 12 cm wide strip
  would bring it to about 300 mm, but the roll then stands about 5 mm further out all
  round.
- **Opening**: the foam sits about 4 mm inside the gold band on each side, so the opening
  at the roll is about 140 x 190 mm until the foam gives.

## Checks carried out

- Every STL is a single watertight solid and fits the P1S with room to spare.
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
- All the small stones are clear, where the real crown mixes pale blue and white.
- The front and back arch shape is inferred, as noted above.
- The inside of the band is about 148 x 198 mm (143 x 193 mm with the ermine band
  fitted). It is a display piece and sits on top of the head rather than down over it.
  Add foam pads inside if you want to wear it.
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
