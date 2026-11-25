# Bill of materials — R92

One rover, using separate off-the-shelf modules. Choose one computer and one depth camera.

[Download the purchasing list as CSV](docs/build/MOSS_BOM.csv).

**US sourcing:** [15 November 2026 shopping workbook, CSV and supplier links](docs/build/purchasing/us-2026-11-15/). This Orange Pi Zero 3W + Gemini 2 list is a work in progress: some offers are not the cheapest, and some packs contain more parts than one rover needs. Required quantities, pack quantities and remaining checks are documented separately.

## Control and audio

| Item | Quantity | Note |
|---|---:|---|
| Adafruit QT Py ESP32-S3, 8 MB flash, no PSRAM, ref.5426 | 1 |  |
| Adafruit Terminal Block BFF, ref.6495 | 1 |  |
| Adafruit INA219 STEMMA QT, ref.904 | 1 |  |
| STEMMA QT cable, 300 mm, ref.5384 | 1 |  |
| Cytron MDD10A Rev2 dual motor driver | 1 |  |
| Waveshare Bus Servo Adapter A | 1 |  |
| MAX98357A amplifier module | 1 |  |
| Speaker, 3 W, 4 ohm | 1 |  |
| Acoustic splash membrane and compatible adhesive | 1 | EPTFE or non woven fabric membrane. |

## Drive

**Before buying motors:** JGB37-520 is a motor family, not a complete specification. This build uses the 12 V, 110 rpm output, 90:1 version with a Hall encoder and a 6 mm D-shaft. Check the voltage and output speed on the supplier listing and motor label; the gearbox ratio alone does not identify the version. Do not connect a 6 V motor to the rover battery following this guide.

| Item | Quantity | Note |
|---|---:|---|
| JGB37-520, 12 V, 90:1, 110 rpm, Hall encoder, 6 mm D-shaft | 2 |  |
| 625 bearing | 12 |  |
| 608 bearing | 4 |  |
| 626 bearing | 4 |  |
| LK05 — shaft collar, 5 mm bore, Ø10 × 5 mm | 12 |  |
| LK06 — shaft collar, 6 mm bore, Ø11 × 5 mm | 2 |  |
| LK08 — shaft collar, 8 mm bore, Ø16 × 8 mm | 4 |  |
| Smooth steel axle, 5 ×70 mm finished length | 6 | Check the physical stack before cutting stock. |
| Smooth steel axle, 6 ×77 mm finished length | 2 |  |
| Smooth steel axle, 8 ×87 mm finished length | 2 |  |
| Rigid motor-to-shaft coupling, 6 mm bores | 2 |  |
| HEX12 metal wheel hub, 6 mm bore, 18 mm length | 2 |  |

LK05/LK06/LK08 are guide identifiers for purchased shaft collars, also called lock rings. [All spacer and collar references](docs/build/PART_REFERENCES.md).

## Arm, gripper and body

| Item | Quantity | Note |
|---|---:|---|
| ST3215 12 V serial bus servo | 5 | Keep the original servo screw packs. |
| CF35-12 constant-force gripper servo | 1 |  |
| 3010 fan, 12 V | 2 |  |
| Magnet, 20 ×10 ×2 mm | 4 | Glue into the pockets with epoxy; check polarity before gluing. |
| Small two-part epoxy adhesive kit, two tubes (resin + hardener) | 1 kit | For gluing the four bin magnets and joining the two-piece hull and cover when printing on a smaller printer. |
| M3 brass heat-set insert, OD4 mm, length 6 mm | 11 | 10 in the hull and 1 in the LiDAR base. |

## Power and wiring — module-based rover

**Optional custom battery:** [3S4P / twelve EVE 21700 cells — parts and illustrated build](hardware/power/custom-3s4p-battery/). Uses a **ChangFa 3S 30 A balancing BMS**, with a rated capacity of 20 Ah. The recorded workshop pack envelope is **140 × 73 × 48 mm (L × W × H)**; check final clearance with the BMS and insulation fitted. Usable capacity and runtime are not yet measured. The 110 × 67 × 35 mm dimensions below refer to the earlier compact pack, **not** this custom build. Choose one battery solution; do not add both to the shopping list.

| Item | Quantity | Note |
|---|---:|---|
| 12-cell battery pack, 3S4P, with BMS | 1 | 110 × 67 × 35 mm. |
| 12.6 V CC/CV charger for the selected 3S pack | 1 |  |
| Emergency stop LA16-11ZS/A, 16 mm | 1 | NC contact to QT Py SCK/GND, using v5 firmware: [two-wire track-stop wiring](docs/build/WIRING.md#5-connect-the-two-wire-track-stop-button). Logic input only; not in the motor-power path. |
| KCD1-5-101EN round rocker switch, 12 V LED, 20 mm mounting hole | 1 | [PADPAD](https://www.lazada.co.th/products/led-dc12v-20a-20-kcd1-5-101en-onoff-round-rocker-toggle-switch-push-button-switch-20mm-i2389441284-s11758134838.html), listed 20 A / 12 V DC. Select **สวิตช์1ตัว+ยางกันน้ำ** for the switch with splash cap. |
| Inline blade-fuse holder, 14 AWG | 1 |  |
| ATC blade fuse, 15 A | 1 |  |
| Amass XT30 male/female connector pair | 6 |  |
| DC099 rear charging socket, 5.5 × 2.1 mm, 11 mm mounting hole | 1 | [DIYsound](https://www.lazada.co.th/products/diysound-dc099-11mm-female-size-55-21mm-dc-099-jack-socket-55x21-mm-metal-dc-socket-power-socket-gold-female-dc-jack-dc099-i2791212067-s14534609557.html), **DC099 เงิน #061-2**, listed 5 A / 30 V. |
| Battery female charging lead, 5.5 × 2.1 mm, 18 AWG | 1 | [MookMig](https://www.lazada.co.th/products/jack-dc-male-18awg-pvc-5521-powerbox-i2148060041-s7690922637.html), **ตัวเมีย 0.3M 18AWG**. Stock length 300 mm. |
| DC male barrel plug — computer power branch | 1 | Jetson: **5.5 × 2.5 mm**, 9.5 mm barrel, centre positive ([NVIDIA specification](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/orin_nano/docs/jetson_orin_nano_devkit_carrier_board_specification_sp.pdf)). Pi option: choose the plug that matches the input of the selected 5 V power supply. These are alternatives. |
| DC male barrel plug, 5.5 × 2.1 mm — servo power branch | 1 | For the Waveshare Bus Servo Adapter A ([Waveshare specification](https://docs.waveshare.com/Bus_Servo_Adapter_A)). |
| Internal male charging lead, 5.5 × 2.1 mm, 18 AWG | 1 | [MookMig](https://www.lazada.co.th/products/jack-dc-male-18awg-pvc-5521-powerbox-i2148060041-s7690922633.html), **ตัวผู้ 0.3M 18AWG**. Stock length 300 mm; trim to the fitted route. The complete mating connection must carry 5 A. |
| Wire, ferrules and heat-shrink | 1 lot |  |
| GameSir Nova 2 Lite gamepad with wireless USB receiver | 1 | For manual driving; include the wireless USB receiver. Used successfully on MOSS. |
| USB-C to USB-A cable, 30 cm | 3 |  |
| RealSense camera cable | 1 | [Lazada product link](https://www.lazada.co.th/products/i16248699269-s127506585857.html) · RealSense option only. |

## Choose one computer

| Item | Quantity | Note |
|---|---:|---|
| NVIDIA Jetson Orin Nano Super Developer Kit | 1 | Use the Jetson carrier. |
| OR Raspberry Pi5 with its cooler, storage and appropriate 5 V supply | 1 | Use the Pi carrier and the mounting screws and spacers supplied with the HAT. |

USB hubs and their power supplies belong to the computer options, not the common shopping list. Check port count, peripheral power and hull clearance for the chosen configuration.

## Sensors

| Item | Quantity | Note |
|---|---:|---|
| Intel RealSense D455 OR Orbbec Gemini 2 | 1 | Use the matching printed insert(s); these are alternatives. |
| SLAMTEC RPLIDAR C1 | 1 |  |
| Wrist USB camera for the R30 mount | 1 | PCB mounting-hole pattern: 21 × 13.5 mm. |

## Fasteners by assembly

Quantities are for one rover. Use the assembly step to locate each fastener.

| Assembly | Fasteners for one rover |
|---|---|
| Choose the hull and fit the inserts | 11 × M3 heat-set insert, OD4 mm, length 6 mm; 6 × Split hull only: M4 × 15 socket-head screw; 6 × Split hull only: M4 hex nut, 7 mm across flats |
| Build the six road wheels | 18 × M3 × 35 socket-head screw; 18 × M3 hex nut |
| Build the two drive wheels | 6 × M3 × 20 socket-head screw; 6 × M3 hex nut |
| Build the two idler wheels | 6 × M3 × 25 socket-head screw; 6 × M3 hex nut |
| Fit the motors and inner bearing retainers | 8 × M4 × 20 socket-head screw; 8 × M4 hex nut; 12 × M3 × 8 socket-head screw |
| Fit the inner track frames | 6 × M4 × 15 socket-head screw; 6 × M4 hex nut |
| Fit the drive axles and outer bearing covers | 6 × M3 × 15 socket-head screw; 6 × M3 hex nut |
| Fit the idler slides and tensioners | 16 × M3 × 15 socket-head screw; 16 × M3 hex nut; 4 × M4 × 35 socket-head screw; 8 × M4 hex nut; 4 × M4 washer |
| Close the track frames | 4 × M4 × 60 socket-head screw; 4 × M4 hex nut |
| Fit the driver and controller | 4 × M3 × 6 socket-head screw; 6 × M2 × 6 screw, non-countersunk |
| Fit the speaker and amplifier | 2 × M3 × 6 socket-head screw; 2 × M2 × 6 screw, non-countersunk |
| Fit the computer carrier and servo adapter | 2 × M3 × 6 socket-head screw; 2 × M3 × 8 socket-head screw; 4 × M2.5 × 8 screw, non-countersunk; 2 × Jetson only: M3 × 8 socket-head screw, no washer |
| Fit the camera option | 2 × RealSense only: M4 × 10 socket-head screw; 2 × Gemini only: M3 × 8 socket-head screw |
| Fit the LiDAR carriage | 2 × M3 × 10 socket-head screw; 4 × M2.5 × 6 socket-head screw; 1 × M3 × 20 socket-head screw |
| Fit power distribution and cooling | 4 × M2.5 × 10 low-head screw, head diameter 5 mm maximum |
| Fit the arm plate and build the arm | 4 × M3 × 10 socket-head screw; 4 × M4 × 25 countersunk 90-degree screw; 4 × M4 hex nut; 20 × Kit screw: M2 × 6, original servo head; 37 × Kit screw: M3 × 6, original servo head |
| Build the gripper and wrist camera | 11 × Kit screw: M3 × 6 cross-head ISO7045; 6 × Kit screw: #1-42 x3/16 inch typeAB; 4 × M2 × 6 screw, non-countersunk, for wrist camera PCB; 2 × M3 × 10 socket-head screw, for wrist camera bracket; 2 × M3 hex nut, for wrist camera bracket |
| Close the hull and fit the bin | 10 × M3 × 10 countersunk 90-degree screw, head diameter 6.4 mm maximum; 4 × M3 × 10 countersunk 90-degree screw, head diameter 5.6 mm maximum |

Screw lengths are measured under the head, except countersunk screws, which use their full length. Retain the original heads supplied with the servo and gripper kits. Camera screw sets are alternatives.

[Measured fastener lengths](docs/build/FASTENER_MEASUREMENTS.md). Pi/HAT mounting hardware is supplied with the HAT; no separate screw purchase is added.

The supplied computer carriers are for the NVIDIA Jetson Orin Nano and Raspberry Pi 5. Choose one carrier and one camera option.

See the [assembly cards](docs/build/ASSEMBLY.md).

## Adhesive for the split hull and cover

Use the same two-part epoxy kit listed above. Retain the six M4 hull fixings and the four cover mounting screws.
