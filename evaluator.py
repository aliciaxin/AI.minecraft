import sys
import json

def evaluation_function(state):
    nearest = state["nearestMonster"]
    health = state["health"]

    if nearest and nearest["distance"] < 3:
        return {"action": "look", "position": nearest["monsterPosition"]}
    return {"action": "look", "position": None}

for line in sys.stdin:
    state = json.loads(line)
    print(json.dumps(evaluation_function(state)), flush=True)