Garter star replica - print files
=================================

Size: 125 mm across the points, 5.2 mm thick. One print in four colours, no painting.
Nothing here has been printed yet. Have someone qualified check the design before it's used.

Files
  garter-star.3mf      The whole star as one four-colour object for Bambu Studio (Bambu Lab P2S with AMS).
                       Each part states its colour, and its filament number: 1 white (star), 2 gold, 3 blue, 4 red.
  stl/1-star-white.stl   The same four colours as separate meshes, already lined up and lying on their backs.
  stl/2-gold.stl         Use these only if the 3MF does not open as one object: load all four at once and
  stl/3-blue.stl         answer Yes when the slicer asks whether to load them as one object with several
  stl/4-red.stl          parts, then give each part its filament.
  garter-star-picture.png   What it should look like.

Opening the 3MF in Bambu Studio
  - A current Bambu Studio (version 2.9) reads the colours when the file is dragged in and should open its
    "Import Model" window, showing the star in white, gold, blue and red. Press Next, see that each colour
    is matched to the filament of that colour, and press Confirm. Do not press Skip there: Skip loads the
    star in one colour.
  - An older Bambu Studio, or another slicer, ignores the colours and uses the filament numbers above.
  - Either way, look at the star on screen before slicing. If it is all one colour, open it in the Objects
    list and give each part its filament.
  - Checked: the file loads without errors in Bambu Studio 2.9.2 run from the command line, and opens and
    slices for the P2S in OrcaSlicer 2.5.4 (a slicer built from Bambu Studio) in four filaments, about
    1 h 40 min. Not checked: the "Import Model" window of Bambu Studio itself, which is described here from
    Bambu Studio's published source, and a real print.

Printing
  - PLA, 0.4 mm nozzle, 0.12 mm layers, 3 walls, 25% infill. Back on the bed, no supports.
  - Colours: white for the rays and the four quarters behind the cross, gold for the rings, letters,
    buckle and strap tip, blue for the garter and strap, red for the cross. Green is not used.
    A silver or light grey filament in place of the white would look closer to a real star.
  - Only five layers (3.2 to 3.8 mm up) use all four colours. Below them it is all white, above them all gold.
    Expect about 16 colour changes and a small purge tower.
  - About 23 g of PLA for the star itself, plus a few grams of purge.

After printing
  - The back has a shallow bed, 51 x 6.3 mm, for a bought brooch bar pin with a safety catch
    (50 mm long bar, about 5.5 mm wide). Glue it in upright with the hinge toward the top point.
    If your pin's bar is another size, change Bar length and Bar width on the Brooch pin in the design first.
  - The pin's point is sharp: keep the catch closed when the star is not being worn.
    The ray tips are rounded but still pointed.
