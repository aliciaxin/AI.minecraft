class GameNode():
    """
    Game tree node class. Node stores a game tree state, the number of rollouts it has received, and number of wins it is predicted to lead to.
    """
    def __init__(self, state, rollout_num=0, wins=0):
        self.state = state
        self.rollout_num = rollout_num
            # TODO make sure this is actually N_i(n)
        self.wins = wins
        self.children = dict()
            # dictionary of action -> node with next state

    #TODO possibly implement better utility function
        # may possibly have to update tree search helper to account for updated utility function
    def getUtility(self):
        return self.wins/self.rollout_num

    #TODO implement
        # please return empty list if no legal actions (not None)
    def getLegalActions(self):
        return None

    #TODO implement
    def getSuccessorState(self, action):
        return None 
    
    def getSuccessor(self, action):
        """
        Return node for successor state of (state, action) pair if it exists in the tree.
        Create it if not.
        """
        if action in self.children:
            return self.children[action]
        else:
            succ_state = self.getSuccessorState(action)
            succ = GameNode(succ_state)
            self.children[action] = succ
            return succ