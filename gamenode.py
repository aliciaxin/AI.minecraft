# WORK IN PROGRESS: GameNodes for Minecraft zombie combat game tree
    # TODO implement getLegalActions, reward, getSuccessorState functions
    # TODO CL: better commenting and docstrings for written functions

import sys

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

    #TODO this function should check if there's an obstacle that would prevent a mob from moving in the applicable direction
    def getLegalActions(self):
        """
        Determine the legal actions from the current node. 
        Possible actions all include a movement direction and swing if cooldown is over. Actions are fwd_attk, back_attk, jump_fwd_attk, wait (stay still and swing).
        Returns the set of legal actions or an empty set if none exist.
        """
        mob = self.state["nearestMonster"]

        # if the agent's health is 0, there is no mob, or the mob's health is 0, then there are no legal next actions (terminal state)
        sys.stderr.write(f"health 0: {self.state["health"] <= 0} \n")
        sys.stderr.write(f"mob DNE: {mob is None} \n")
        if not mob is None:
            sys.stderr.write(f"mob health 0: {mob["health"] <= 0} \n")

        if self.state["health"] <= 0 or mob is None or mob["health"] <= 0:
            sys.stderr.write(f"no legal actions \n")
            return set()

        # since the actions all include an attack, whether the agent actually performs the attack 
        # (whether the cooldown is over) is checked when an action is given to the agent to do

        return {"fwd_attk", "back_attk", "jump_fwd_attk", "wait"}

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
        sys.stderr.write(f"SUCCESSOR \n")
        sys.stderr.write(f"self node state before: {self.state} \n")

        # weapon information for iron sword
            # TODO make this more flexible (take this as param)
            # TODO make sure that the tester uses an iron sword
        weapon_baseDamage = 6.0
        weapon_critMultiplier = 1.5

        # const next = JSON.parse(JSON.stringify(state))
        next = self.state.copy()
        opp = next["nearestMonster"].copy()

        # if (!next.nearestMonster) return next
        # TODO is None? or dne?
            # how does null get translated between js and python?
        if opp is None:
            return next

        # // update timers
        # if (next.attackCooldown > 0) next.attackCooldown--
        # if (next.invulnTicks > 0) next.invulnTicks--
        # if (opp.attackCooldown > 0) opp.attackCooldown--
        # if (opp.invulnTicks > 0) opp.invulnTicks--
        
        # update timers
        if next["attackCooldown"] > 0:
            next["attackCooldown"] -= 1
        if next["invulnTicks"] > 0:
            next["invulnTicks"] -= 1
        if opp["attackCooldown"] > 0:
            opp["attackCooldown"] -= 1 
        if opp["invulnTicks"] > 0:
            opp["invulnTicks"] -= 1

        # // minecraft's player walking speed is ~0.21 blocks/tick
        # if (action === 'fwd_attk' || action === 'jump_fwd_attk') {  // bot moves closer to mob
        #     opp.distance -= 0.21
        # } else if (action === 'back_attk' || action === 'backwrd') {    // bot moves further away from mob
        #     opp.distance += 0.21
        # }

        # minecraft's player walking speed is ~0.21 blocks/tick
        if action == "fwd_attk" or action == "jump_fwd_attk":
            opp["distance"] -= 0.21
        elif action == "back_attk":
            opp["distance"] += 0.21

        # // minecraft's jump height is 0.42 blocks/tick
        # if (action === 'jump_fwd_attk' && next.onGround) {
        #     next.velocity.y = 0.42
        #     next.onGround = false
        # }
        # if (!next.onGround) {        // bot is not on ground
        #     next.velocity.y -= 0.08  // minecraft subtracts 0.08 from velocity.y
        #     next.velocity.y *= 0.98  // minecraft multiplies velocity.y by 0.98 
            
        #     opp.diff_y -= next.velocity.y // diff_y = zombie.position.y - bot.entity.position.y

        #     // bot has reached the ground
        #     if (opp.diff_y >= 0) {
        #         opp.diff_y = 0        // reset diff_y
        #         next.velocity.y = 0
        #         next.onGround = true
        #     }
        # }

        # minecraft's jump height is 0.42 blocks/tick
        if action == 'jump_fwd_attk' and next["onGround"]:
            # TODO how does the nested velocity thing work...
            next["velocity"]["y"] = 0.42
            next["onGround"] = False
        if not next["onGround"]:        # bot is not on ground
            next["velocity"]["y"] -= 0.08  # minecraft subtracts 0.08 from velocity.y
            next["velocity"]["y"] *= 0.98  # minecraft multiplies velocity.y by 0.98 
            
            opp["diff_y"] -= next["velocity"]["y"] # diff_y = zombie.position.y - bot.entity.position.y

            # bot has reached the ground
            if opp["diff_y"] >= 0:
                opp["diff_y"] = 0        # reset diff_y
                next["velocity"]["y"] = 0
                next["onGround"] = True

        # // zombie chasing bot
        # if (opp.distance > 1.5){
        #     opp.distance -= 0.23  // assuming zombie speed is ~0.23 blocks/tick
        # }

        # zombie chasing bot
        if opp["distance"] > 1.5:
            opp["distance"] -= 0.23  # assuming zombie speed is ~0.23 blocks/tick

        # // bot attacking
        # if (opp.distance <= 3.0 && next.attackCooldown === 0 && opp.invulnTicks === 0) {
        #     const isCrit = !next.onGround && next.velocity.y < 0
        #     opp.health -= isCrit ? weapon.baseDamage * weapon.critMultiplier : weapon.baseDamage
        #     opp.distance += isCrit ? 1.2 : 0.8   // knockback placehodler
        #     next.attackCooldown = 13 // rounded up for simplicity
        #     opp.invulnTicks = 10
        # }

        # bot attacking
        if opp["distance"] <= 3.0 and next["attackCooldown"] == 0 and opp["invulnTicks"] == 0:
            isCrit = not next["onGround"] and next["velocity"]["y"] < 0
            if isCrit:
                opp["health"] -= weapon_baseDamage * weapon_critMultiplier
                opp["distance"] += 1.2 # knockback
            else:
                opp["health"] -= weapon_baseDamage
                opp["distance"] += 0.8 # knockback
            next["attackCooldown"] = 13 # rounded up for simplicity
            opp["invulnTicks"] = 10 #TODO should this only happen if they get hit?
            # TODO are we assuming that the agent hits?

        # // zombie attacking
        # if (opp.distance <= 1.8 && opp.attackCooldown === 0 && next.invulnTicks === 0) {
        #     next.health -= 3.0
        #     opp.attackCooldown = 20
        #     next.invulnTicks = 10
        # }

        # zombie attacking
        if opp["distance"] <= 1.8 and opp["attackCooldown"] == 0 and next["invulnTicks"] == 0:
            next["health"] -= 3.0
            opp["attackCooldown"] = 20
            next["invulnTicks"] = 10

        sys.stderr.write(f"self node state after: {self.state} \n")
        sys.stderr.write(f"next node state: {next} \n")
        # return next
        return next
    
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
                succ.utility = self.reward()
            self.children[action] = succ
            return succ

    # list of all actions associated with existing children of given node
    def getChildActions(self):
        return set(list(self.children))

    # given list of (action, child) pairs, add them to the current node's children
    def updateChildren(self, child_list):
        for a, child in child_list:
            self.children[a] = child