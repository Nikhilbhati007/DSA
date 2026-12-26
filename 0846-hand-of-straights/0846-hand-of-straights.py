from collections import Counter
class Solution(object):
    def isNStraightHand(self, hand, groupSize):

        if len(hand) % groupSize != 0:
            return False
        freq = Counter(hand)
        hand.sort()
        for card in hand:
            if freq[card] > 0:
                for i in range(groupSize):
                    if freq[card + i] == 0:
                        return False
                    freq[card + i] -= 1

        return True