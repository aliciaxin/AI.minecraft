import sys
import json

def evaluation_function(state):

    evaluation = 0
    nearest = state["nearestMonster"]
    distance = nearest["distance"] if nearest is not None else 0
    health = state["health"]

    "define the evaluation function here"
    evaluation = health

    print(evaluation)
    return evaluation

for line in sys.stdin:
    state = json.loads(line)
    print(json.dumps(evaluation_function(state)), flush=True)
