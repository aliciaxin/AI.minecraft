# WORK IN PROGRESS: Monte Carlo Tree Search policy
    # TODO node expansion
    # TODO rollout policy
    # TODO set up parameters: ex. maximum time, c

from math import log
from gamenode import GameNode

# TODO CL: implement
    # to start: generate one child from a randomly selected legal action at the given node
    # will have to update this since the action space is too large to do every possible action but this may not be a good sampling technique
def expand():
    return None

# TODO CL: implement
def rollout():
    return None


# helper for recursive monte carlo tree search 
def MCTSHelper(current_node, c):
#def MCTSHelper(current_node, t, max_time, c):
    """
    Explore one branch of the Monte Carlo Tree Search tree.
    Returns number of additional wins and additional rollouts from the current node
    """ 

    # TODO figure out how the time stopper interacts with leaf nodes
    # if the max time has been reached, stop expanding the tree and return utility of the current node
    # if t > max_time:
    #     # return number of new wins at the current node and number of additional rollouts (none)
    #     return 0, 0
    
    # if the node is a leaf node, generate its best child and perform a rollout
    #TODO check that this works for an explicitly declared dict
    if not current_node.children:
        # TODO decide whether to generate multiple children - probably do? or at least want to randomly select from actions that haven't been taken yet
        child_node = expand(current_node)
            # TODO implement expand
            # TODO figure out if parent will be updated properly from within expand
            # TODO remember to deal with terminal states here
                #  if terminal state is reached, return true utility
                # # TODO check if it's possible to hit non-leaf node terminal
                #     # probably just delete this and put it in leaf condition
                # if len(actions) == 0:
                #     return current_node.true_utility(), current_node.rollout_number
                #         # TODO implement true_utility
        wins_est = rollout(child_node)
            # TODO implement rollout

        return wins_est, 1
            # since this node was a leaf, it had no children, 
            # so its utility is directly based on the new child's utility and number of rollouts executed here
    
    # otherwise, select a child to explore based on its UCB1 value
    else:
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
            ucb = (child_node.getUtility()/child_node.rollout_number) + c*(log(current_node.rollout_number)/child_node.rollout_number)**0.5
            if ucb > max_ucb:
                max_ucb = ucb
                max_child = child_node
        # select the child with the greatest UCB
        new_wins, new_rollouts = MCTSHelper(max_child, c)
        #new_wins, new_rollouts = MCTSHelper(max_child, t+1, max_time, c)
            # TODO time counter only gets incremented here
        # incorporate the utility measurement of the child 
        current_node.rollout_number += new_rollouts
        current_node.wins += new_wins
            # TODO figure out how to actually do the utility
            # may want to just do it as win% like in textbook and store win# instead of utility in states
        return new_wins, new_rollouts
        
#TODO issue with doing this recursively and not having a stored tree is that you can
# reach the same state from multiple paths so you'll have multiple copies of the same 
# state in the tree and do redundant simulations --> optimize for this

# search function
def MonteCarloTreeSearch(state, max_time, c):
    """
    Monte Carlo Tree Search with UCB1 underlying selection policy.
    Returns action to which the most rollouts are allocated.
    """
    node = GameNode(state)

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
        if succ.rollout_number > max_rollout_num:
            max_rollout_num = succ.rollout_number
            max_action = a
    return max_action




    # create the tree 
    #tree = new Node(state)

    # time tracker
        # TODO possibly change from tree depth counter to an overall timer
    # t = 0
    # # continue expanding tree while the 
    # while t <= max_time:
    #     #leaf = select(tree)
    #     #child = expand(leaf)
    #     #result = simulate(child)
    #     #back-propagate(result, child)
    #     t += 1

    #return action in actions(state) with highest number of rollouts
    #TODO see if the action with max number of rollouts can be stored continuously so that this loop is not continued
    
    # get legal actions from the current state
    # follow those to all the subsequent states and count their


def test():
    state = "true"
    MonteCarloTreeSearch(state, 1, 2**0.5)

#test()