"""Boat hire: reads a question as JSON and gives the answer as JSON. All amounts in cents."""
import json
import sys

HOUR = {"rowing": 800, "sailing": 2000}


def price(boat, hours):
    """The first hour in full, every further hour at half price."""
    return HOUR[boat] + (hours - 1) * HOUR[boat] // 2


JOBS = {"price": price}

if __name__ == "__main__":
    asked = json.load(sys.stdin)
    print(json.dumps(JOBS[asked["job"]](*asked["with"])))
