# WORK IN PROGRESS: Monte Carlo Tree Search policy
    # TODO node expansion
    # TODO rollout policy
    # TODO set up parameters: ex. maximum time, c
    #   add later: n (rollout number)

from math import log
from gamenode import GameNode
from random import choice as random_choice

# TODO CL: implement
    # to start: generate one child from a randomly selected legal action at the given node
    # will have to update this since the action space is too large to do every possible action but this may not be a good sampling technique
def expand(current_node):
    # get all legal actions
    actions = current_node.getLegalActions()
    # get all the actions that have not already been used to generate a child
        # set difference between all legal actions and actions that have already been used to create a child
    actions = actions - current_node.getChildActions()
    # randomly choose one action and use it to generate a successor
    a = random_choice(actions)
    child_node = current_node.getSuccessor(a)
    # update the current node's dictionary of children
    current_node.updateChildren([(a, child_node)])
    return child_node

# TODO CL: implement
    # by default, rollout policy is to choose an action for the agent uar
    # needs a function to return the reward for the terminal states --> assume this will be in utility
    # later, add ability to run multiple rollouts per node
def rollout(current_node):
    # while the state is not terminal, use a random action to get a successor
    while not current_node.isTerminal():
        actions = current_node.getLegalActions()
        a = random_choice(actions)
        current_node = current_node.getSuccessor(a)
    # return the reward for the first terminal state 
    return current_node.utility

# def backup(current_node):
#     current_node.rollout_num += 1
#     # TODO update utility
#     current_node.updateUtility(rollout(current_node))

def maxchild(self, c):
    # get all legal actions from the current node
    actions = self.getLegalActions()
    # calculate UCB for all the legal actions
    child_node = None
    max_ucb, max_child = 0, None
    for action in actions:
        # use the action to get the subsequent child node
        child_node = self.getSuccessor(action)
        # calculate UCB
            # UCB_i(n) = U_i(n)/N_i(n) + c sqrt(log(N(parent(n)))/N(n))
        ucb = (child_node.getUtility()/child_node.rollout_number) + c*(log(self.rollout_number)/child_node.rollout_number)**0.5
        if ucb > max_ucb:
            max_ucb = ucb
            max_child = child_node
    return max_child

# 
def select_expand_policy(current_node, c):
    while not current_node.isTerminal():
        if len(current_node.children) != len(current_node.getLegalActions()):
            return expand(current_node)
        else:
            current_node = current_node.maxchild(c)
    return current_node

def backup(current_node, rollout_est):
    while current_node:
        current_node.rollout_num += 1
        # update utility using rollout values
        current_node.utility += rollout_est
        current_node = current_node.parent

#TODO I don't want to do their backup because what happens when you can reach a node through multiple parents

# helper for recursive monte carlo tree search 
def MCTSHelper(current_node, c):
#def MCTSHelper(current_node, t, max_time, c):
    """
    Explore one branch of the Monte Carlo Tree Search tree.
    Returns number of additional wins and additional rollouts from the current node
    """ 

    # #TODO handle finding terminal state

    # TODO figure out how the time stopper interacts with leaf nodes
    # if the max time has been reached, stop expanding the tree and return utility of the current node
    # if t > max_time:
    #     # return number of new wins at the current node and number of additional rollouts (none)
    #     return 0, 0

    #TODO
    # if the node is terminal, return utility at that node and update rollout count by 1
    if current_node.isTerminal():
        current_node.rollout_num += 1
        # TODO update utility
        # current_node.wins += 1
        current_node.updateUtility(1)
        return current_node

    # TODO if node is not fully expanded then expand
    # if the node is a leaf node, generate its best child and perform a rollout
    #TODO check that this works for an explicitly declared dict
    if len(current_node.children) != len(current_node.getLegalActions()):
        # TODO decide whether to generate multiple children - probably do? or at least want to randomly select from actions that haven't been taken yet
        rollout_node = expand(current_node)
            # TODO implement expand
            # TODO figure out if parent will be updated properly from within expand
            # TODO remember to deal with terminal states here
                #  if terminal state is reached, return true utility
                # # TODO check if it's possible to hit non-leaf node terminal
                #     # probably just delete this and put it in leaf condition
                # if len(actions) == 0:
                #     return current_node.true_utility(), current_node.rollout_number
                #         # TODO implement true_utility
    
    # otherwise, select a child to explore based on its UCB1 value
    else:
        # find the best child using ucb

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
        rollout_node = max_child
        
        # # select the child with the greatest UCB
        # new_wins, new_rollouts = MCTSHelper(max_child, c)
        # #new_wins, new_rollouts = MCTSHelper(max_child, t+1, max_time, c)
        #     # TODO time counter only gets incremented here
        # # incorporate the utility measurement of the child 
        # current_node.rollout_number += new_rollouts
        # current_node.wins += new_wins
        #     # TODO figure out how to actually do the utility
        #     # may want to just do it as win% like in textbook and store win# instead of utility in states
        # return new_wins, new_rollouts

    # reward_est = rollout(rollout_node)
    # current_node.rollout_number += 1
    # # TODO make utility update more generalized
    # current_node.wins += reward_est
    # MCTSHelper(rollout_node, c)
    # return current_node
    
    # return current_node
        # since this node was a leaf, it had no children, 
        # so its utility is directly based on the new child's utility and number of rollouts executed here
        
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

    # TODO sort out stopping time - separate times and depths?
        # currently expands limited number of nodes (t nodes - reaches a leaf t times)
    # run MCTS helper to build game tree from the current node
    t = 0
    while t < max_time:
        # end_node = select_expand_policy(node, c)
        # rollout_est = rollout(end_node)
        # backup(end_node, rollout_est)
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
    MonteCarloTreeSearch(state, 1, 2**0.5, 1)
        # rollout number

#test()