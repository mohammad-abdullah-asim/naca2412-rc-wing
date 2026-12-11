# Simulations: NACA 2412 airfoil and wing (XFLR5)

These are aerodynamic simulations of the NACA 2412 wing in this repository. They were run in **XFLR5 v6.62**, a free program for model aircraft. XFLR5 combines two tools:

- **XFoil**, which simulates the airfoil (the 2D cross-section of the wing).
- **A vortex-lattice method (VLM)**, which simulates the full 3D wing.

The wing geometry was taken from the SolidWorks model, not typed in from memory. Simulations of the whole plane are in the **naca2412-rc-plane** repository, in its `simulations` folder. That covers the tail and fuselage, pitch stability, where to put the CG, drag and flying speeds.

![The wing in XFLR5, with the lift along the span drawn in green](images/xflr5-wing.jpg)

## Results at a glance

| What | Result |
|---|---|
| Airfoil best lift-to-drag ratio (L/D) | about 62 at Re 160k, and about 67 at Re 200k |
| Airfoil maximum lift coefficient (Cl max) | 1.31–1.33 between Re 130k and 300k |
| Wing lift slope | 0.081 per degree (4.66 per radian) |
| Wing zero-lift angle | −2.0° |
| Wing maximum lift (first section reaches its own maximum) | CL ≈ 1.23 at 13.5° |
| Where the wing stalls first | about 365 mm from the centreline, just inside the flap |
| Wing on its own, best L/D | about 25, at CL 0.45 |

## What the words mean

- **Reynolds number (Re)** describes how "thick" the air feels to the wing. It grows with speed and chord. This wing at 12 m/s runs at Re 240,000 at the root and 168,000 at the tip. Small RC planes fly at low Reynolds numbers, where airfoils behave quite differently from full-size aircraft. That is why the polars below are run at these values.
- **Cl / CL (lift coefficient)** is lift with the effects of speed and size removed, so different wings can be compared. A lower-case **Cl** is for the airfoil (2D); an upper-case **CL** is for the whole wing (3D). **Cd / CD** is the same idea for drag. **Cm** is the same idea for the pitching moment, the twisting force that pushes the nose up or down.
- **Angle of attack (α)** is the angle between the wing's chord line and the oncoming air.
- **Polar** is the set of results for one airfoil at one Reynolds number: lift, drag and moment at every angle of attack.
- **L/D** is lift divided by drag. A higher L/D means the wing makes lift more efficiently.
- **Induced drag** is the drag that comes from making lift. It is caused by the air spilling around the wingtips, and it grows quickly at high CL. **Profile drag** is skin friction plus pressure drag, and it is present even at zero lift.

## 1. The airfoil (NACA 2412)

![NACA 2412 polars](images/airfoil-polars.png)

**Settings:** XFoil batch analysis with 159 points and free transition. Ncrit was 9, the usual value for a smooth model in calm air. Angle of attack went from −10° to 20° in 0.5° steps, at 12 Reynolds numbers from 30k to 3M. The same was done for the **NACA 0009**, which is used for the plane's tail.

| Re | Cl max | at α | Cd min | best L/D | at α | zero-lift α | lift slope (/°) |
|---|---|---|---|---|---|---|---|
| 100k | 1.29 | 12.0° | 0.0156 | 50 | 7.0° | −1.6° | 0.137 |
| 130k | 1.31 | 13.0° | 0.0127 | 57 | 6.5° | −2.1° | 0.125 |
| 160k | 1.32 | 13.0° | 0.0111 | 62 | 6.5° | −2.2° | 0.121 |
| 200k | 1.31 | 13.5° | 0.0098 | 67 | 6.5° | −2.2° | 0.120 |
| 300k | 1.33 | 15.0° | 0.0077 | 77 | 6.0° | −2.1° | 0.119 |
| 500k | 1.38 | 15.5° | 0.0063 | 89 | 5.5° | −2.1° | 0.118 |

What this shows:

- The NACA 2412 keeps a fairly constant maximum lift of about 1.3 across the whole RC speed range. Its drag rises quickly as the Reynolds number falls, so a slow, small plane pays more drag for the same lift.
- The small kink in the lift curve between −1° and +1° is a **laminar separation bubble**. At low Reynolds numbers, the air on the lower surface briefly separates and reattaches. XFoil shows this effect, and real low-Re airfoils have it too.
- **Sanity check:** at Re 3 million, XFLR5 gives a zero-lift angle of −2.2° and a Cl max of 1.76. NACA's wind-tunnel data for this airfoil give about −2° and about 1.7 (Abbott and von Doenhoff, *Theory of Wing Sections*). XFoil is known to over-predict maximum lift slightly, and it does here.
- Below about Re 60k, XFoil's results for this airfoil become unreliable. Those polars are included for completeness, but the wing never flies there at normal speeds.

## 2. The wing

![Wing lift and drag](images/wing-lift-drag.png)

**Settings:**
- Model: the wing exactly as built. It spans 1,960 mm, with a 300 mm chord across the 80 mm fuselage gap, tapering to 210 mm at the tip. The leading edge is swept back 27 mm, with no dihedral and no washout.
- Mesh: 13 panels from the leading edge to the trailing edge (cosine spacing), and 22 spanwise panels on each side.
- Method: XFLR5's ring-vortex VLM (VLM2) with viscous drag. XFLR5 takes the profile drag from the polars above, at each section's own Reynolds number.
- Conditions: 12 m/s at sea-level air density. The wing is set at 0°, so α is the wing's own angle of attack. (On the plane it is fitted at +3° to the fuselage.)

What this shows:

- The **lift slope** of the whole wing is 0.081 per degree, which is lower than the airfoil's 0.12. A finite wing loses some lift to the air spilling around its tips, and an aspect ratio of 7.6 is moderate.
- **Induced drag** (orange) is small in cruise but takes over at high lift. **Profile drag** (green) is almost constant until near the stall.
- XFLR5's span efficiency comes out at about 1.0, which means the lift is spread along the span almost like an ideal (elliptical) wing. This is mostly because the taper ratio is 0.7. On the real plane, the fuselage and wing joint will lower this.
- **The best L/D of about 25 is for the bare wing only.** The whole plane is much lower; see the plane repository.

![Where the wing stalls first](images/span-loading.png)

The chart above shows the lift along one half of the wing.
- **Blue** is the wing near the stall. **Orange** is the wing in cruise.
- **The dashed line** is the most lift the airfoil can make at that point's Reynolds number.
- The wing stalls first where the blue line touches the dashed line. That happens **about 365 mm from the centreline**, in the flap section and just inside where the ailerons start (472 mm).
- This is good for a trainer, because the ailerons keep working at the very start of a stall.
- However, without washout the wing's lift is spread almost evenly along the span. So the ailerons are only about 0.01 in Cl behind, and the stall will spread over them quickly. **Do not count on aileron control in a full stall.**

## Limits of these simulations

- **Stall is only estimated.** The VLM is a linear method. XFLR5 can only report the point where the first wing section reaches the airfoil's maximum lift; it cannot model what happens after the wing stalls.
- **XFoil tends to over-predict maximum lift** slightly. At low Reynolds numbers its drag results depend on the transition setting (Ncrit).
- **Flaps and ailerons are not deflected** in these runs.
- **Nothing here has been checked against flight or wind-tunnel tests.**

## Files

| File | What it is |
|---|---|
| `naca2412-wing.xfl` | The XFLR5 project: both airfoils, all 24 polars, and the wing with its analysis and operating points. Open it in XFLR5 v6.62 or newer. |
| `naca2412-wing-only.xml` | The wing definition in XFLR5's XML format (Plane → Import plane from XML) |
| `polars/` | All 24 airfoil polars as text: NACA 2412 and NACA 0009, at Re 30k to 3M |
| `wing-only_polar_T1_12ms.txt` | Wing polar at a fixed speed of 12 m/s: CL, CD (induced and profile) and Cm against α |
| `wing-only_oppoint_alpha*.txt` | Lift and drag along the span at 4.5° (cruise) and 13.5° (near stall) |
| `analyse_wing.py` | The Python script that reads these files, works out the numbers above and draws the plots (`python analyse_wing.py`) |
| `results-summary.json` | The numbers the script works out |
| `images/` | The plots and the XFLR5 view |
