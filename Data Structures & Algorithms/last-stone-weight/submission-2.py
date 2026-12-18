class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        while (len(stones) >= 2):
            
            heaviest = max(stones)
            stones.remove(heaviest)
            second_heaviest = max(stones)
            stones.remove(second_heaviest)

            if (heaviest - second_heaviest) != 0:
                stones.append(heaviest - second_heaviest)

        return stones[0] if stones else 0
