
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize != 0:
            return False
        hand.sort()
        while hand:
            st=hand[0]
            for i in range(groupSize):
                nxt=st+i
                if nxt not in hand:
                    return False
                hand.remove(nxt)
        return True    