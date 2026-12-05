# Six voice commands on MOSS

In this workshop take on 5 December 2026, a builder spoke six English commands into the microphone on the rover’s wrist. MOSS answered through its speaker and moved under its own power. Recognition, skill selection, speech synthesis and motion control ran on the Jetson Orin Nano Super.

[Watch the uncut 1 min 57 s demonstration](https://x.com/metrox_eth/status/2129099856966721714) · [Read the six recorded events](take.jsonl)

| What the operator said | What the robot measured |
| --- | --- |
| “Check your battery.” | The motor controller reported **12.15 V** from the battery monitor. |
| “Put your arm in the ready position.” | The arm unfolded. Joint feedback confirmed the ready pose. |
| “Put your arm in the driving position.” | The arm folded back for travel. Joint feedback confirmed the driving pose. |
| “Turn right ninety degrees.” | The C1 LiDAR measured **89.3° to the right**. Both track outputs returned to zero. |
| “Drive forward fifty centimeters.” | The LiDAR measured **49.5 cm forward** in the new heading, with 1 mm of lateral displacement. Both track outputs returned to zero. |
| “Put your arm in the ready position.” | The arm unfolded again and held the ready pose for the last shot. |

Both tracks reached 80% controller output during the turn and the drive. The LiDAR also moved about 13 cm sideways during the turn. These are estimates at the sensor from a single take on the workshop floor. Repeatability across surfaces and accuracy against an external reference still need testing.

## From speech to motion

1. **Kroko** transcribes English from the wrist microphone. The listener waits for the end of the phrase. In rehearsal it sometimes heard “one metal” for “one meter”. The filmed script uses a fixed vocabulary and accepts spoken variants of the requested direction and distance. [Kroko ASR](https://huggingface.co/Banafo/Kroko-ASR)
2. **RAON-1 Nano**, running locally in 4-bit quantization, selects one registered **DimOS** skill. The operator speaks each line in turn. The program checks that the recognized command and the model’s choice agree before calling the skill. DimOS runs on Ubuntu 22.04 on this rover. [RAON model](https://huggingface.co/KRAFTON/Raon-1-nano-gguf) · [DimOS](https://github.com/dimensionalOS/dimos)
3. **KittenTTS 2 Nano** uses the **Serena** voice to acknowledge a movement. The arm skill uses the same ready and driving poses as VR teleoperation. The base skill sends track commands and uses successive LiDAR scans to measure progress. Once feedback confirms the action, Serena speaks the result. [KittenTTS](https://github.com/KittenML/KittenTTS)

The audio path for the take was the wrist-camera microphone and a JBL GO 2 connected by its analog jack to a Ugreen USB audio adapter. After filming, we added a soft rising cue that continues through the synthesizer’s leading silence. The operator heard the full “Got it” on both listening trials. A quiet 85 Hz signal every ten minutes kept the battery-powered speaker available for a spoken check after 16 minutes without speech.

## Inspect the take from a fresh checkout

Run this from the repository root with Python 3. It reads the recording locally and prints the actual transcript, skill and feedback for each command.

```sh
python3 experiments/local-voice/replay.py
```

Each line of [the recording](take.jsonl) includes the recognized phrase, selected skill, action timestamps and measured result. Negative yaw means a right turn. The two elements in `outputs` are the final left and right track commands. Spoken-result fields record the text submitted for synthesis. Independent microphone scoring of the replies was disabled during filming.

The live setup also uses a workshop `moss-vr` blueprint, the arm-pose RPC, a telemetry helper, local model weights and the rover’s calibration. The public checkout contains the base adapter, LiDAR processing and cockpit. It does not yet include the complete live voice runtime, so the command above replays the evidence without opening a microphone or commanding hardware. See the [software guide](../../Software.md) for the published rover software.
