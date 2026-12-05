# The story so far

MOSS started with me cleaning my street by hand, two or three hours under the sun. In Thailand it rains a lot, and everything on the road ends up in the ocean. People go and clean the beaches as if the mess came from the sea; it comes from the streets. I didn't want to live in a dirty street, and I didn't want to burn cleaning under the tropical sun. So I built a robot.

The idea behind it is older than the robot. Years ago I printed an e-NABLE prosthetic hand, and I saw what happens when a design is free and a maker with a printer picks it up. If every maker with a workshop builds one or two small robots for their own neighbourhood, the litter problem gets solved everywhere at once. Parents and their kids, or any maker, build one over two or three weekends. There is electronics in it, programming, 3D printing, and at the end something useful rolls out the door.

## September 2026

**9 to 15 September.** The idea, said out loud on a bigger rover we already had: drive it in the street, pick up the trash, put it in a bin on the rover. I am fast with a bag. A robot will need time before it is autonomous and enduring. So the sooner we start, and the more of us there are, the better. At 4 am one night I gave Astra, my GPT agent, the components I had lying around, a Raspberry Pi, an SO-101 arm, and "have fun, you can use Fusion, make me a prototype of a robot that can carry this". Tracks, TPU, 3D printing and litter collection came in the next 45 minutes, in a handful of short messages. Since then the CAD is drawn in Codex, one precise instruction at a time, and checked in Fusion. On the 15th, a 40-second concept video, before a single part existed.

**16 to 19 September.** Two printers for three days. The bin and a track the first evening, the hull in black PETG on the 18th. By the 19th, 113 parts on the bench, shafts and bearings in bags next to them. On Discord, the first people showed up: one wants a robot for his yard and offers to design a board for the encoders, one has an SO-101 pair in Canada and wants a real use for cheap robots, one has never touched robotics and wants to clean beaches. Welcome onboard, we'll learn together.

**20 September.** Both motors turned on the bench, encoders counting. The same evening, the electronics went into the hull and the Jetson booted from the battery. I posted a 12-second clip of it, "MOSS is taking shape". Robit quoted it to his followers, and it went round a corner of Twitter: 49,000 views by morning, 110,000 the next day, a thousand new people following the build. That is when the project stopped being mine alone. The same day, the MOSS × Jev demo went up: Jev, TypeSafe AI's decision model, choosing every step of a pickup on physics recorded in MuJoCo, replayed in your browser.

**22 September.** First drive. Tracks on, the rover moving and turning on the floor under its own motors, still tethered.

**24 September.** The simulator went public, and the same day Jonathan Hawkins imported the MOSS body into his microduck-lab and started training a pick-up policy by reinforcement learning, 32 copies of the rover in parallel. First contributor from outside.

**26 September.** The arm. A standard SO-101 bolted on, with the NormaCore parallel-jaw gripper, widened to a 90 mm grip, and a camera in the hand. Folded over the bin, it looks like the video. A reader looked at the photo and said the shoulder looked weak; it became issue #2. The same day, a team in the Netherlands building a larger autonomous litter-picking robot, X17, got in touch: "we're building its bigger brother, let's connect".

**28 and 29 September.** NormaCore, whose gripper is on the robot, granted us hardware and became the first partner. Dimensional, who make dimOS, the software MOSS runs on, approved a hardware grant the next day. Chris Matthieu from RealSense saw MOSS roll and pointed us to their close-range update: depth from 12 cm with the camera we already had.

**30 September.** Dirac Robotics offered to build a calibrated simulation of MOSS, so that what works in MuJoCo has a chance of working on the floor.

## October 2026

**1 October.** V0.5, the CAD redrawn on the real robot, release candidate for the open source files, with a film to show it. The same evening, a call with Tnkr, who turn open source robots into kits: the parts in a box, with an assembly guide where you can look inside the robot.

**2 October.** Tnkr announced, waitlist open. Jonathan published his results: 87 grasps out of 88 in simulation.

**3 October.** V0.6 makes the hardware modular: Pi or Jetson, RealSense or Gemini, same chassis. And the "Meet the fam" card: OpenAI (Codex Physical Builds), Dimensional, NormaCore, Tnkr, Dirac Robotics, microduck-lab. We help each other.

**16 to 25 October.** I published the V0.6 / R92 build and took MOSS out on the roadside. I drove it with a gamepad over tarmac, a slope and grass, straight from the battery switch. [Released build files](https://github.com/metrox-eth/moss/releases/tag/v0.6-r92) · [First roadside drive](https://x.com/metrox_eth/status/2114238128903045532)

## November 2026

**2 November.** A detector can spot a can and a leaf. I only want MOSS to reach for one of them. I tested YOLO and Jev on outdoor photos. Of 146 labelled litter crops, Jev selected 86. It left all 73 checked non-litter crops alone. This gave me a way to test the decision before putting the arm in the loop. [Photos, scores and replay](experiments/litter-pick-or-pass/)

**5 November.** I tried routing a copy of MOSS Core with Zap. The tracks came out shorter, but 29 connections were still open, so I kept the existing layout. [Side-by-side PCB review](experiments/moss-core-zap/)

**8 November.** Nick got his MOSS rolling in Europe. The day before, we were talking about wheel hubs and gear ratios. Then I got to see a robot someone else had printed and assembled take its first drive. [Watch Nick’s build move](https://x.com/metrox_eth/status/2119257516957978732)

That same day I tried deformable plastic bottles in MuJoCo 4 using Dirac Robotics’ MOSS model. In the simulation the arm deployed on approach, squeezed a bottle and released it into the bin. A thin wrapper slipped out during the turn. The motion was scripted and the grip still needed calibration on the real rover. [Watch the simulation](https://x.com/metrox_eth/status/2119297457335218346)

**9 November.** The thin lead on the battery’s charging jack got warm at 5 A. I switched to 18 AWG charging leads, a new rear socket and a higher-current main switch, updated the hull openings and documented the ChangFa balancing BMS. [Electrical update video](https://x.com/metrox_eth/status/2119750997216281086) · [Battery guide](hardware/power/custom-3s4p-battery/)

**13–15 November.** Builders needed to see where the electronics went. I added two CAD views of the installed modules, including the Cytron MDD10A, and tidied up the parts list. Only the four track-tensioner screws need washers. The choice of USB hub depends on the onboard computer. I also worked on the US sourcing list that went on GitHub on the 25th. [Electronics mounting views](docs/build/ASSEMBLY.md#hull-electronics-and-sensors) · [US purchasing list](docs/build/purchasing/us-2026-11-15/)

**16–17 November.** The custom pack finally took a full charge. I could start reprinting the hull for the new switch and charging port. The following day I published the wiring guide I’d wanted when builders first asked how to connect everything. MOSS Core went on hold while I kept building with separate modules. [Battery milestone](https://x.com/metrox_eth/status/2122368437070766185) · [Illustrated wiring guide](docs/build/WIRING.md)

**25 November.** The assembled fourth build ran on the new pack. Its 20 Ah rating comes from the twelve EVE cells. A collection run is still needed to measure runtime. That evening I drove it from a VR headset for the first time. My left wrist steered the tracks and my right hand moved the arm. [Battery smoke test](https://x.com/metrox_eth/status/2125476825442971947) · [First VR drive](https://x.com/metrox_eth/status/2125558517675557044)

**26 November.** With a VR controller in each hand, I drove the tracks, aimed the gripper and put a cardboard box, a piece of paper and a can into the bin. All three fit in one take. It gave me a real pickup sequence to compare later experiments against. [Watch the teleoperated run](https://x.com/metrox_eth/status/2125940119056355749)

## December 2026

**1 December.** This time Astra helped MOSS aim for the middle of a crumpled piece of paper. The jaws opened, closed on the paper and lifted it. I saw the lift. The trial ended without a confirmed drop into the bin. We also had a workshop recorder for the front and wrist cameras, depth and timestamped control observations, so we could replay an approach alongside the commands. [Watch the paper lift](https://x.com/metrox_eth/status/2127731262060474734)

**2 December.** MOSS appeared in the community hardware challenge in OpenAI’s *Cooking with Codex*, episode 2. The hosts recognised the arm on top of the rover. [Jump to MOSS at 5:03](https://www.youtube.com/watch?v=JlOGuapN_5k&t=303s)

**5 December.** I asked MOSS to check its battery, unfold and park its arm, turn right, drive forward and unfold the arm again. Serena told me what it was about to do. All six commands ran locally on the Jetson in one take. [Watch the demo](https://x.com/metrox_eth/status/2129099856966721714) · [Read the measurements](experiments/local-voice/)

## Next

Take the longer-running rover back outside, record teleoperated pickups and measure how often it can get litter all the way into the bin on its own.
