# Hardware

The current mechanical package is [V0.6 / R92](https://github.com/metrox-eth/moss/releases/tag/v0.6-r92). [Download CAD, STL & 3MF](https://github.com/metrox-eth/moss/releases/download/v0.6-r92/MOSS_R92_Mechanical_20261024.zip) · [Build guide](https://www.showrobotics.ai/moss/build/). It contains individual STL files, editable Fusion source, STEP solid geometry, per-part revisions and attribution. Third-party electronics reference models remain in the internal integration assembly.

See the [print catalogue](../3DPrinting.md), [BOM](../BOM.md) and [assembly guide](../Assembly.md). Choose the one-piece hull or the current R92 two-piece alternative. The two-piece native Fusion sources are supplied separately from the main one-piece CAD set.

`bench/` retains the raw bench traces. The 20 September INA219 trace is not a motor-current measurement.

## Custom battery

[3S4P battery build tutorial](power/custom-3s4p-battery/) — complete illustrated guide for twelve EVE 50E 21700 cells and a **ChangFa 3S 30 A BMS with passive balancing**. Includes the four-wire sense harness, B−/C− power wiring, charger activation, a 15 A blade fuse, 12 AWG main leads, 14 AWG fuse-holder pigtails, 130 mm heat-shrink and fishpaper. Rated 20 Ah from the cell specifications; actual capacity and collection runtime still need measuring. Read the workshop disclaimer before considering this build.

## Electronics prototypes

[MOSS CORE V0.7 — Prototype](electronics/moss-core-v0.7/) is an unbuilt board design. **Core development is on hold.** The working rover uses separate modules, including a QT Py controller and a Cytron MDD10A. The archived review includes editable KiCad files, component views, grouped BOM, connector guide, Gerbers and static review evidence. **Updated 1 November 2026:** black 82 × 79 mm rectangular layout, vertical battery/servo/speaker headers, large connector labels and a 74 × 71 mm chassis mounting pattern, new routing and combined Orange Pi clearance evidence. The integrated converter, six-wire motor connectors, consolidated Cytron link and H1 GND connection remain. Per-motor current sensing, fan outputs and the compact host-branch fuse remain. **Not fabricated yet: not production-ready or hardware-qualified.** Electrical, connector and real-load review is welcome. Hardware revision letters are reserved for fabricated iterations.

The matching [V0.7 hull prototype](mechanical/moss-v0.7-hull/) provides STEP, STL, editable Fusion geometry and rebuild sources for the 74 × 71 mm fixings, five cable-tie bridges and divider notch. The updated [wiring harness](electronics/moss-core-v0.7/harness/) includes one six-wire cable per motor, the grouped Cytron link, a detachable STOP tail, an offline viewer and a prototype quotation package. These are V0.7 prototypes; they do not replace the released V0.6/R92 build.

[MOSS Core V0.8 notes](electronics/moss-core-v0.8/) collect observations to revisit after testing the V0.7 prototype.

[MOSS Core V1D](electronics/moss-core-v1d/) is retained as the previous routed design review. Its assumptions and package are historical; it is not the current V0.7 design.

[V1C](electronics/moss-core-v1c/) is retained for traceability and **must not be fabricated** because of a physical-pin mapping error; see the [critical erratum](electronics/moss-core-v1d/V1C_CRITICAL_ERRATA.txt).
