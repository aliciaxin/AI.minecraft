# WORK IN PROGRESS: GameNodes for Minecraft zombie combat game tree
    # TODO implement getLegalActions, reward, getSuccessorState functions
    # TODO CL: better commenting and docstrings for written functions

class GameNode():
    """
    Game tree node class. Node stores a game tree state, the number of rollouts it has received, and number of wins it is predicted to lead to.
    """
    def __init__(self, state, rollout_num=0, utility=0):
        self.state = state
        self.rollout_num = rollout_num
        self.children = dict()
            # dictionary of action -> node with next state
        self.utility = utility

    def getState(self):
        return self.state

    def getRolloutNumber(self):
        return self.rollout_num

    #TODO implement
    def getLegalActions(self):
        """
        Determine the legal actions from the current node. 
        Returns the set of legal actions or an empty set if none exist.
        """
        mob = self.state["nearestMonster"]
        if self.state["health"] <= 0 or mob is None or mob["health"] <= 0:
            return set()
        return {"fwd_attk", "wait"}

    def isTerminal(self):
        m = self.state["nearestMonster"]
        # it is a terminal state if bot is dead OR zombie is gone OR zombie is dead
        return self.state['health'] <= 0 or m is None or m['health'] <= 0

    # TODO implement
        # if the state is terminal, return its reward
        # most basic version is to return 1 if it is a win and 0 if it is a loss
        # AX attempted very basic reward model. a problem that I anticipate: could return NEGATIVE NUMBERS
    def reward(self):
        r = self.state['health']
        m = self.state["nearestMonster"]
        if m is not None:
            r = r - m['health']
        return r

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
            succ = GameNode(succ_state)
            # if the state is terminal, establish its utility as its reward
            if succ.isTerminal():
                succ.utility = self.reward
            self.children[action] = succ
            return succ

    # list of all actions associated with existing children of given node
    def getChildActions(self):
        return self.children.keys

    # given list of (action, child) pairs, add them to the current node's children
    def updateChildren(self, child_list):
        for a, child in child_list:
            self.children[a] = child