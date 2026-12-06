class GameNode():
    """
    Game tree node class. Node stores a game tree state, the number of rollouts it has received, and number of wins it is predicted to lead to.
    """
    def __init__(self, state, parent, rollout_num=0, wins=0, utility=0):
        self.state = state
        self.rollout_num = rollout_num
            # TODO make sure this is actually N_i(n)
        self.wins = wins
        self.parent = parent
        self.children = dict()
            # dictionary of action -> node with next state
        self.utility = utility

    def getState(self):
        return self.state

    def getRolloutNumber(self):
        return self.rollout_num

    def getWins(self):
        return self.wins

    #TODO implement
        # please return a set, and an empty set if no legal actions (not None)
    def getLegalActions(self):
        return None

    def isTerminal(self):
        return len(self.getLegalActions()) == 0

    # TODO implement
        # if the state is terminal, return its reward
        # most basic version is to return 1 if it is a win and 0 if it is a loss
    def reward(self):
        return None

    #TODO 
        # this actually seems very complicated, maybe we can hold off on this?
            #  possibly implement better utility function
            # may possibly have to update tree search helper to account for updated utility function
    # def getUtility(self):
    #     # if state is terminal, return whether it's a win or loss
    #     if self.isTerminal():
    #         return self.wins
    #     # otherwise, return
    #     return self.wins/self.rollout_num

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
            succ = GameNode(succ_state, self)
            # if the state is terminal, establish its utility as its reward
            if succ.isTerminal():
                succ.utility = self.reward
            self.children[action] = succ
            return succ

    def getChildActions(self):
        return self.children.keys

    # def isChildAction(self, action):
    #     return action in self.children

    # given list of (action, child) pairs, add them to the current node's children
    def updateChildren(self, child_list):
        for a, child in child_list:
            self.children[a] = child