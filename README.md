# NACA 2412 RC Wing: Open-Source CAD with Internal Structure

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24987155.svg)](https://doi.org/10.5281/zenodo.24987155)

A SolidWorks model of a built-up RC wing using the **NACA 2412** airfoil, **built and flown at DBFC 2026 (GIKI, Pakistan)**. The internal structure is modelled, not just the outer shape: ribs, the carbon spar tube, shear webs, aft spar, D-box, root-bay sheeting, flaps and ailerons with hinge strips, servo bays, wire routing and the root joint. Laser-cut rib files, printable 1:1 rib templates and drawings are included.

![NACA 2412 wing, full view](images/wing-full.png)

## Why this exists

Most free wing models online show only the outer skin, or a simple rib-and-spar sketch. This one models the structure piece by piece, so you can see how the parts fit together and cut real parts from it.

It was designed for the **2026 rules of DBFC** (an RC aircraft design-build-fly competition held at GIKI, Pakistan). Those rules limit the span to 2 m, ask for two payloads dropped one at a time, and score aerobatics, including inverted flight. That is why the wing uses the NACA 2412: a classic sport and aerobatic airfoil that is only slightly cambered, so it flies upside down almost as well as the right way up.

![Internal structure with the top sheeting hidden](images/wing-internal.png)

## Key specifications

| Item | Value |
|---|---|
| Airfoil | NACA 2412, same along the whole span, no washout |
| Panel length | 940 mm (two panels) |
| Span (assembled) | 1,960 mm, with an 80 mm wide fuselage between the panels (not included) |
| Root chord / tip chord | 300 mm / 210 mm (taper ratio 0.7) |
| Planform | leading edge swept back 27 mm, trailing edge swept forward 63 mm; the 30% chord line is straight and square to the root, so the spar tube runs straight |
| Wing area | about 0.50 m² (0.48 m² for the two panels alone) |
| Aspect ratio | about 7.6 |
| Wing thickness | 12%: 36 mm at the root, 25 mm at the tip |
| Ribs | 14 per panel, 72 mm apart (exact positions on drawing sheet 1); 2 mm thick, except the root rib and tip rib (3 mm) |
| Main spar | 16 × 14 mm carbon tube at 30% chord, from the root face to the tip rib (modelled; the ribs have 16.5 mm holes for it) |
| Shear webs | one on each side of the spar tube, in every bay; 3 mm at the root, thinning to 2 mm at the tip |
| Aft spar | 3 mm web pieces at 68% chord, in every bay |
| D-box | 1 mm sheet top and bottom, from a solid leading-edge block back to the front shear web |
| Root-bay sheeting | 1 mm, top and bottom, from the root rib to rib 3, between the rear shear web and the aft spar |
| Hinge line | 72% chord, 1 mm hinge gap |
| Flaps | inboard, rib 1 to rib 7 (431 mm long) |
| Ailerons | outboard, rib 7 to the tip (503 mm long) |

## How the structure works

- **Ribs** give the wing its shape. Each one is cut to the NACA 2412 outline at its own chord length, 1 mm undersize where the sheeting covers it.
- **Main spar.** A 16 mm carbon tube (14 mm inside) runs along the 30% chord line, where the wing is thickest, from the root face to the tip rib. It carries most of the bending load. Two shear webs sit in each bay between the ribs, one on each side of the tube.
- **Aft spar.** 3 mm web pieces in each bay at 68% chord. It gives the hinge line a solid backbone.
- **D-box.** The front of the wing is sheeted with 1 mm sheet on top and bottom, back to the front shear web, around a solid leading-edge block (10 mm deep at the root, 7 mm at the tip). This closed "D"-shaped box resists twisting.
- **Root-bay sheeting.** The first two bays (root rib to rib 3) are sheeted top and bottom back to the aft spar, making the most heavily loaded part of the wing a stiff closed box.
- **Flaps and ailerons** are separate parts, hinged at 72% chord behind a 5 mm hinge strip, with slots for the hinges and bevelled front edges. Each has its own ribs at the same positions as the wing ribs, and a 15 mm wide wedge-shaped trailing edge.
- **Servo bays.** One for the flap (between ribs 3 and 4) and one for the aileron (between ribs 10 and 11). Each has a removable 1.5 mm hatch on the underside of the wing with two 6 × 3 mm rails on it, so the servo sits inside the wing. The flap and aileron each have a solid block next to their servo bay for the control horn.
- **Wire routing.** Holes through ribs 2 to 10 (23 mm at rib 2, shrinking to 16 mm at rib 10) carry the servo leads toward the root. On the built wing, the leads leave through a square cutout in the root rib, just behind the spar-tube hole. That cutout is not in the model.
- **Root joint.** The panels plug onto a joiner that is not part of this model:
  - **Joiner and stop.** The 3 mm root rib holds the open end of the spar tube. The joiner slides into the tube from the root and stops against a 5 mm plug inside the tube, 218 mm from the root face.
  - **Doubler.** Behind the spar, a 3 mm doubler is glued to the root rib's inner face.
  - **Bolt.** An M4 nylon bolt from inside the fuselage passes through a 5.5 mm hole in the root rib and the doubler, and screws into a T-nut on a 20 × 20 × 3 mm pad. This holds the panel on.
  - **Pin.** A 5 mm carbon pin goes through a 5 mm hole in the root rib, the doubler and a 15 × 15 × 19 mm block, and sticks 20 mm out of the root face into the fuselage side. It stops the panel twisting around the joiner.
  - **Not modelled:** the joiner, the bolt, the T-nut and the pin.

![Section through the flap servo bay](images/section.png)

| Root joint | Servo bay |
|---|---|
| ![Root joint](images/root-joint.png) | ![Servo bay](images/servo-bay.png) |

## Simulations

The `simulations/` folder has aerodynamic simulations of this wing, made in XFLR5 (a free airfoil and wing analysis program for model aircraft). It holds NACA 2412 airfoil polars at RC Reynolds numbers, and a 3D analysis of the wing that shows its lift, its drag and where it stalls first.

- The airfoil's maximum lift coefficient stays at about 1.3 across the RC speed range. Its best lift-to-drag ratio is about 62 at Reynolds number 160,000.
- The whole wing's lift slope is 0.081 per degree. It reaches its first stall about 365 mm from the centreline, just inboard of the ailerons.

All the plots, settings and limits, and the XFLR5 project file, are in [simulations/README.md](simulations/README.md). Simulations of the whole plane, with tail and fuselage, are in the [naca2412-rc-plane](https://github.com/mohammad-abdullah-asim/naca2412-rc-plane) project.

![Where the wing stalls first](simulations/images/span-loading.png)

## Not included

- **Joiner, fuselage and centre section** (not modelled)
- **Root-joint hardware:** the M4 nylon bolt, the T-nut and the 5 mm carbon pin (the holes and blocks for them are modelled)
- **The wiring cutout in the root rib** (on the built wing, a square cutout just behind the spar-tube hole; cut one to suit)
- **Covering film** behind the D-box (not modelled)
- Off-the-shelf hardware: servos, horns, pushrods, hinges and screws

## Files

```
naca2412-rc-wing/
├── cad/                         SolidWorks files (zipped, with the drawing file) and a STEP file
├── rib-templates/               DXF outlines for laser cutting, plus printable 1:1 PDF templates
├── drawings/                    PDF drawings with key dimensions
├── images/                      renders
├── simulations/                 XFLR5 project, airfoil polars and wing analysis (see its README)
├── naca2412-wing-preview.stl    3D preview (click it on GitHub to rotate the model)
├── CITATION.cff
├── LICENSE.md
└── README.md
```

- **SolidWorks:** made in SolidWorks 2026. It opens in that version or newer. The parts show some rebuild warnings when they open; they are warnings, not errors, and the geometry is complete.
- **No SolidWorks?** Open the `.STEP` file in Fusion 360, Onshape, FreeCAD, CATIA or almost any other CAD program.
- The model contains one wing panel. Mirror it to make the other side.

## Building notes

- **Ribs and plates:** laser-cut them from the DXF files (1:1 scale, millimetres), or print the PDF templates at 100% and cut by hand. Each template page has a 100 mm check square, so measure it before cutting to confirm your printer didn't scale the page. Cut 2 of each piece (one per panel).
  - The DXF set covers ribs 01 to 14, the flap and aileron ribs, the root doubler and the T-nut pad.
  - Each outline is the root-side face of the piece. The ribs taper very slightly across their thickness, so sand them to the line of the sheeting.
- **Part thicknesses** (from the model):
  - ribs: 2 mm; root rib (rib 01) and tip rib (rib 14): 3 mm
  - flap and aileron ribs: 2 mm; the aileron's tip-end rib: 3 mm
  - shear webs: 3 mm at the root, thinning to 2 mm at the tip
  - aft spar: 3 mm; wing hinge strip: 5 mm
  - D-box and root-bay sheeting: 1 mm
  - root doubler and T-nut pad: 3 mm
  - servo hatches: 1.5 mm; servo rails: 6 × 3 mm
- **Also needed (not modelled):** a joiner to suit the 14 mm bore of the tube, an M4 nylon bolt and T-nut, and a 5 mm carbon rod for the pin.
- **Glue:** the webs are separate short pieces, one per bay, glued between the ribs. The spar tube runs continuously through the ribs.

## Status and limitations

- **Built and flown at DBFC 2026 (GIKI, Pakistan).**
- No strength or weight figures are given here. Check the structure for your own aircraft and loads before building.

## How to cite

If you use or adapt this design, please credit it. Use the **"Cite this repository"** button on GitHub, or cite the DOI [10.5281/zenodo.24987155](https://doi.org/10.5281/zenodo.24987155), which always points to the latest version.

## License

This work is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt it for any purpose, including commercially, as long as you give credit. See `LICENSE.md`.

## Credits

- **Author:** Mohammad Abdullah Asim, Islamabad, Pakistan
- **Airfoil:** NACA 2412, from the NACA four-digit series. Coordinates from Airfoil Tools.
- **Acknowledgement:** design calculations and modelling done by the author.
