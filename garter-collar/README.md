# Garter collar - printable replica

A full-size replica of an Order of the Garter collar: 14 rose medallions and 14 rope
knots joined in a ring by small metal rings, with a St George pendant at the front.
Every piece is a flat 3 mm print. The colours are printed in, level with the gold lines,
so nothing is painted.

![The collar laid flat](preview/collar_laid_flat.png)

Nothing here has been printed yet. Print one medallion first and check it before
printing the rest. Have someone qualified check the design before it is used.

## What is in this folder

| Path | What it is |
|---|---|
| `print/` | Six plate files (3MF) for a Bambu Lab P2S, every part with its colour |
| `stl/` | One STL per colour of each piece, for any other slicer |
| `preview/` | Pictures of the collar, one medallion and knot, and the pendant |

## Printing

All in PLA, 0.4 mm nozzle, 0.2 mm layers, 3 walls, solid infill, plain back on the bed,
no supports. The plate files carry the wall and infill settings; check that your slicer
kept them.

| Plate file | Holds | Filaments | Rough time |
|---|---|---|---|
| `plate-1_...` | 8 medallions | 1 gold, 2 blue, 3 green, 4 red | 3 h |
| `plate-2_...` | 6 medallions | 1 gold, 2 blue, 3 green, 4 red | 2 h 30 |
| `plate-3_...` | 9 knots | gold | 2 h 30 |
| `plate-4_...` | 5 knots | gold | 1 h 30 |
| `plate-5_...` | the pendant | 1 gold, 2 white, 3 green, 4 red | 1 h |
| `plate-6_...` | the pendant's 2 blue tiles | blue | 15 min |

The times are from a test slice, so take them as a guide.

### Opening a plate file in Bambu Studio

Every part in these files states its own colour, the same way the crown's plate files
do. A current Bambu Studio (version 2.9) reads the colours when a file is dragged in and
should open its "Import Model" window, showing the pieces in gold, blue, green and red.
Press Next, see that each colour is matched to the filament of that colour, and press
Confirm. Do not press Skip in that window: Skip loads every piece in one colour.

An older Bambu Studio, or another slicer, ignores the colours and uses the filament
numbers in the table. Either way, check the pieces on screen before slicing. If a
medallion is all one colour, open it in the Objects list and give each part its filament:
medallion 1 gold, band 2 blue, leaves 3 green, petals 4 red.

On the four-colour plates the slicer adds a purge tower at the back right of the bed.
Plates 1 and 2 leave that corner empty for it.

What was checked: each plate file loads without errors in Bambu Studio 2.9.2 run from
the command line, and opens and slices for the P2S in OrcaSlicer 2.5.4 (a slicer built
from Bambu Studio) with four filaments and no clash with the purge tower. What was not:
the "Import Model" window of Bambu Studio itself, which is described here from Bambu
Studio's published source, and a real print.

### Why six plates

One filament changer holds four colours, and the collar has five. The medallions need
gold, blue, green and red. The pendant needs those four and white, which is one too many
to print at once. So the pendant prints with white in slot 2 in place of blue, and its
two blue pieces (the rider's tunic and hat) are small tiles on plate 6 that you glue into
their pockets. There is no skin-coloured filament in the set, so the rider's face, arm
and leg are left gold.

About 200 g of PLA in all, nearly all of it gold, counting what the colour changes waste.

To use the STL files instead: load the four `medallion_*.stl` files together as one
object with four parts (they share one origin), give each part its filament, and make
14 copies. Do the same with `pendant_1` to `pendant_4`. The knot and the two tiles are
single-colour prints.

## To buy

- 58 open jump rings, 8 mm outside, 1.2 mm wire, gold colour (56 join the pieces, 2 hold
  the pendant), and about a dozen spares
- 1 round ring, 25 mm outside, 2 mm wire, gold colour
- Gel superglue, for the two blue tiles
- Two pairs of flat-nose pliers, and tweezers

## Putting it together

1. Lay the pieces face up in a ring: medallion, knot, medallion, knot. Strap ends and
   tassels point outward.
2. Open each small ring by twisting its ends sideways, never by pulling them apart.
3. Where two pieces meet, hook one ring through the pair of holes near the middle of the
   ring and one through the pair further out, and twist each shut.
4. Glue the two blue tiles into the pendant and let the glue set.
5. Hook a small ring through the strap end of the front medallion and round the large
   ring. Hook another through the loop of the pendant and round the large ring.
6. Run a fingernail over every ring and close any whose ends do not meet.

![One medallion and knot](preview/medallion_and_knot.png)

## Size

| | |
|---|---|
| Medallion | 50 mm disc, 58 x 64 mm over its lugs and strap end |
| Knot | 58 x 67 mm |
| Pendant | 72.5 x 80 mm |
| Thickness | 3 mm, with the colours in the top 1 mm |
| Length round the collar | about 1.56 m |
| Laid flat in a ring | about 0.56 m across |
| Pendant below the ring | about 144 mm |

The size is judged from the photos, not measured from the original. The mannequin photo
suggests medallions nearer 56 mm; 50 mm was chosen so that 14 medallions and 14 knots
come to the length the collar has when worn. To change the length, print one medallion
and one knot more or fewer, with four small rings for each pair.

## Where it differs from the photos

- The four ring lugs of each piece sit slightly off-centre, so that 28 stiff pieces can
  lie flat in a ring. The original's are symmetrical.
- The motto is in a bold plain letter 4.2 mm tall, the smallest that prints cleanly, not
  the original's serif letter.
- The pendant is traced from one photo, simplified, and coloured on the front only. The
  lance is a plain thin bar that is part of the one flat piece.
- The rope paths of the knot are drawn by eye and made symmetrical. Their twist is a row
  of shallow grooves.
- The large ring lies flat between two small rings, so that it shows face on.

![The pendant](preview/pendant.png)

## Care

- It is worn round the neck. It is not a toy: keep it from children, and do not wear it
  near machinery or anything that could catch it.
- The small rings and the two tiles are small enough to choke a small child.
- The joining rings are left open (not soldered) and are meant to pull open under a hard
  tug.
- PLA softens in heat, so do not leave it in a hot car or in strong sun behind glass.
