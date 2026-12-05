"""Print the six recorded workshop events using only the Python standard library."""

import json
from pathlib import Path


def feedback(skill, result):
    if skill == "battery_voltage":
        return f"{result['volts']:.2f} V"
    if skill in ("ready_arm", "park_arm"):
        return f"arm pose {result['pose']}"
    if skill == "turn_right":
        return f"yaw {result['yaw_deg']:+.1f} degrees, track outputs {result['outputs']}"
    if skill == "drive_half_meter":
        return f"{result['forward_m'] * 100:.1f} cm forward, track outputs {result['outputs']}"
    raise ValueError(f"Unknown skill in recording: {skill}")


if __name__ == "__main__":
    with Path(__file__).with_name("take.jsonl").open(encoding="utf-8") as take:
        for number, line in enumerate(take, 1):
            event = json.loads(line)
            skill = event["agent_choice"]
            outcome = feedback(skill, event["result"]) if event["status"] == "verified" else event["status"]
            print(f"{number}. {event['heard']} -> {skill} -> {outcome}")
