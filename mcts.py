# WORK IN PROGRESS: Monte Carlo Tree Search policy
    # TODO add depth-limitation where evaluation function is run when depth is reached
    # TODO tidy code, add docstrings
    # TODO fix integration of the utility function
    # TODO testing
    # TODO set up parameters: ex. maximum time, c
    #   add later: n (rollout number)

from math import log
from gamenode import GameNode
from random import choice as random_choice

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
    a = random_choice(actions)
    child_node = current_node.getSuccessor(a)
    # update the current node's dictionary of children
    current_node.updateChildren([(a, child_node)])
    return child_node

## ROLLOUT POLICY
# TODO
    # by default, rollout policy is to choose an action for the agent uar
    # needs a function to return the reward for the terminal states --> assume this will be in utility
    # later, add ability to run multiple rollouts per node
    # TODO need to figure out where the mob's reaction fits into this transition
def rollout(current_node):
    """
    Rollout from current node to the first terminal state encountered. 
    Policy is to randomly choose a legal action and generate a successor state until a terminal
    state is reached.
    Returns the utility of the terminal state.
    """
    # while the state is not terminal, use a random action to get a successor
    while not current_node.isTerminal():
        actions = current_node.getLegalActions()
        a = random_choice(actions)
        current_node = current_node.getSuccessor(a)
    # return the reward for the first terminal state 
    return current_node.reward()

# helper for recursive monte carlo tree search 
def MCTSHelper(current_node, c):
    """
    Explore one path through the Monte Carlo Tree Search tree.
    Returns utility estimate based on rollout for the deepest node explored.
    """ 

    ## TREE POLICY

    # if the node is terminal, get utility using rollout function
    if current_node.isTerminal():
        rollout_val = rollout(current_node)

        # if node is terminal, feeds into rollout to get utility, then gets propagated upwards

    # if node is not fully expanded, then expand and use rollout policy to get utility of child
    #TODO check that this works for an explicitly declared dict
    if len(current_node.children) != len(current_node.getLegalActions()):
        # TODO decide whether to generate multiple children - probably do? or at least want to randomly select from actions that haven't been taken yet
        # expand node to get a child
        child_node = expand(current_node)
        # perform rollout policy from the child to get utility update
        rollout_val = rollout(child_node)
        # update child's number of rollouts and utility (parent updated in backpropagation step)
        child_node.rollout_num += 1
        child_node.utility += rollout_val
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
            # calculate UCB
                # UCB_i(n) = U_i(n)/N_i(n) + c sqrt(log(N(parent(n)))/N(n))
            ucb = (child_node.utility/child_node.rollout_number) + c*(log(current_node.rollout_number)/child_node.rollout_number)**0.5
            if ucb > max_ucb:
                max_ucb = ucb
                max_child = child_node

        # explore best child
        rollout_val = MCTSHelper(max_child, c)


    ## BACKPROPAGATION
    # update current node and return the rollout value (propagates rollout utility value upwards)
    current_node.rollout_num += 1
    current_node.utility += rollout_val
    return rollout_val
        
#TODO issue with doing this recursively and not having a stored tree is that you can
# reach the same state from multiple paths so you'll have multiple copies of the same 
# state in the tree and do redundant simulations --> optimize for this


# search function
def MonteCarloTreeSearch(state, max_time, c):
    """
    Monte Carlo Tree Search with UCB1 underlying selection policy.
    Returns action to which the most rollouts are allocated.
    """
    node = GameNode(state, None)

    # return None immediately if the initial node is a terminal state
        #TODO what action should we actually take if the initial node is a terminal state?
    if node.isTerminal():
        return None

    # TODO sort out stopping time - separate times and depths?
        # currently expands limited number of nodes (t nodes - reaches a leaf t times)
    # run MCTS helper to build game tree from the current node
    t = 0
    while t < max_time:
        MCTSHelper(node, c)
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
    return max_action


def test():
    state = "true"
    MonteCarloTreeSearch(state, 1, 2**0.5)
        # rollout number

#test()