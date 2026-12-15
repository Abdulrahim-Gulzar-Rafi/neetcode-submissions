from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = Counter(nums)
        mp2 = dict()
        for key,val in mp.items():
            if val in mp2:
                mp2[val].append(key)
            else:
                mp2[val] = [key]

        answer = list()
        for i in sorted(mp2, reverse=True):
            for j in mp2[i]:
                answer.append(j)
                k -= 1
                if k == 0:
                    return answer
        return answer