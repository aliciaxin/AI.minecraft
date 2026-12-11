# WORK IN PROGRESS: Monte Carlo Tree Search policy
    # TODO tidy code, add docstrings
    # TODO testing
    # TODO set up parameters: ex. maximum time, c, maximum depth
    #   add later: n (rollout number)

from math import log
from gamenode import GameNode
from evaluator import evaluation_function
from random import choice as random_choice
from random import random
import sys, json

## NODE EXPANSION
# TODO
    # to start: generate one child from a randomly selected legal action at the given node
    # may want to update this since the action space is too large to do every possible action but this may not be a good sampling technique
def expand(current_node):
    """
    Expands the given node by generating a successor node. 
    Samples an action to create the successor uniformly at random from all the legal actions 
    that have not yet been used to create a successor node for the given node.
    Returns the successor node.
    """
    # get all legal actions
    actions = current_node.getLegalActions()
    # get all the actions that have not already been used to generate a child
        # set difference between all legal actions and actions that have already been used to create a child
        #TODO make sure that this set difference works
    actions = actions - current_node.getChildActions()
    # randomly choose one action and use it to generate a successor
    a = random_choice(list(actions))
    child_node = current_node.getSuccessor(a)
    # update the current node's dictionary of children
    current_node.updateChildren([(a, child_node)])
    return child_node

## ROLLOUT POLICY
# TODO
    # by default, rollout policy is to choose an action for the agent uar
    # later, add ability to run multiple rollouts per node
    # TODO need to figure out where the mob's reaction fits into the state transition
def rollout(current_node, max_d):
    """
    Rollout from current node to the first terminal state encountered. 
    Policy is to randomly choose a legal action and generate a successor state until a terminal
    state is reached or the depth limit is reached. If the depth limit is reached before a terminal state is,
    then a heuristic evaluation function is used to estimate the deepest state's utility.
    Returns the utility of the terminal state.
    """
    d = 0
    # while the state is not terminal and depth limit not exceeded, use a random action to get a successor
    while not current_node.isTerminal() and d < max_d:
        actions = current_node.getLegalActions()
        a = random_choice(list(actions))
        current_node = current_node.getSuccessor(a)
        d += 1
    # if a terminal state is reached before the depth limit, return its reward
    if current_node.isTerminal():
        return current_node.reward()
    # otherwise, return the evaluation function at the state when the depth cutoff was reached
    return evaluation_function(current_node.getState())

# helper for recursive monte carlo tree search 
def MCTSHelper(current_node, c, max_d):
    """
    Explore one path through the Monte Carlo Tree Search tree.
    Returns utility estimate based on rollout for the deepest node explored.
    """ 

    ## TREE POLICY

    # if the node is terminal, get utility using rollout function
    if current_node.isTerminal():
        rollout_val = rollout(current_node, max_d)
        # if node is terminal, feeds into rollout to get utility, then gets propagated upwards

    # if node is not fully expanded, then expand and use rollout policy to get utility of child
    #TODO check that this works for an explicitly declared dict
    elif len(current_node.getChildActions()) != len(current_node.getLegalActions()):
        # TODO decide whether to generate multiple children - probably do? or at least want to randomly select from actions that haven't been taken yet
        # expand node to get a child
        child_node = expand(current_node)
        sys.stderr.write(f"new child {child_node.state}\n")
        # perform rollout policy from the child to get utility update
        rollout_val = rollout(child_node, max_d)
        # update child's number of rollouts and utility (parent updated in backpropagation step)
        child_node.rollout_num += 1
        child_node.utility += rollout_val

        sys.stderr.write(f"new child rollouts {child_node.rollout_num}\n")
            # TODO figure out if parent will be updated properly from within expand

        # if node is not fully expanded, expand to get a child, feed child into rollout to get utility, then gets propagated upwards
    
    # otherwise, select best child based on its UCB1 value and explore more paths starting from that child
    else:
        # find the best child using UCB
        # get all legal actions from the current node
        actions = current_node.getLegalActions()
        # calculate UCB for all the legal actions
        child_node = None
        max_ucb, max_child = 0, None
        for action in actions:
            # use the action to get the subsequent child node
            child_node = current_node.getSuccessor(action)

            # if child_node.rollout_num == 0:
            #     sys.stderr.write(f"terminal? {child_node.isTerminal()}\n")
            #     sys.stderr.write(f"children: {current_node.getChildActions()}\n")
            #     sys.stderr.write(f"action {action}\n")
            #     sys.stderr.write(f"child {current_node.children[action].state}\n")
            #     sys.stderr.write(f"zero child: {child_node.state}\n")
            #     ucb = -10
            # calculate UCB
                # UCB_i(n) = U_i(n)/N_i(n) + c sqrt(log(N(parent(n)))/N(n))
            ucb = (child_node.utility/child_node.rollout_num) + c*(log(current_node.rollout_num)/child_node.rollout_num)**0.5

            # NOTE: ties are always broken in favor of the oldest node, this means that the same action is often chosen over and over again, I didn't add tiebreaking because consistent strategy is actually good here - running forward and then backwards doesn't help
            if ucb > max_ucb:
                max_ucb = ucb
                max_child = child_node

        # explore best child
        rollout_val = MCTSHelper(max_child, c, max_d)


    ## BACKPROPAGATION
    # update current node and return the rollout value (propagates rollout utility value upwards)
    current_node.rollout_num += 1
    current_node.utility += rollout_val
    return rollout_val
        
#TODO issue with doing this recursively and not having a stored tree is that you can
# reach the same state from multiple paths so you'll have multiple copies of the same 
# state in the tree and do redundant simulations --> optimize for this


# search function
def MonteCarloTreeSearch(state, max_time, c, max_d):
    """
    Monte Carlo Tree Search with UCB1 underlying selection policy.
    Returns action to which the most rollouts are allocated.
    """
    node = GameNode(state)

    # return None immediately if the initial node is a terminal state
        #TODO what action should we actually take if the initial node is a terminal state?
    if len(node.getLegalActions()) == 0:
        return "wait"

    # TODO sort out stopping time - separate times and depths?
        # currently expands limited number of nodes (t nodes - reaches a leaf t times)
    # run MCTS helper to build game tree from the current node
    t = 0
    while t < max_time:
        MCTSHelper(node, c, max_d)
        t += 1


    #return action in actions(state) with highest number of rollouts
        #TODO see if the action with max number of rollouts can be stored continuously so that this loop is not continued
    # get legal actions from the current state
    actions = node.getLegalActions()
    # follow those to all the subsequent states and count their rollout numbers
    max_action, max_rollout_num = None, 0
    for a in actions:
        succ = node.getSuccessor(a)
        if succ.getRolloutNumber() > max_rollout_num:
            max_rollout_num = succ.getRolloutNumber()
            max_action = a
        sys.stderr.write(f"action and rollout num: {a, succ.getRolloutNumber()} \n")
    
    sys.stderr.write(f"max aciton and rollout num: {max_action, max_rollout_num} \n")
    #print(f"max aciton and rollout num: {max_action, max_rollout_num} \n")

    return max_action

# this passes the result of MonteCarloTreeSearch back to JS
# MCTS parameters copied from test method below
for line in sys.stdin:
    state = json.loads(line)
    sys.stderr.write("for some reason there needs to be a stderr write here for any of them to work... \n")
    #print(json.dumps(MonteCarloTreeSearch(state, 2, 2**0.5, 10)), flush=True)

    #print(json.dumps(MonteCarloTreeSearch(state, 4, 2**0.5, 10)), flush=True)
    #print(json.dumps(MonteCarloTreeSearch(state, 5, 2**0.5, 10)), flush=True)
        # does in fact do the choose one action and keep doing it

    print(json.dumps(MonteCarloTreeSearch(state, 25, 2**0.5, 10)), flush=True)