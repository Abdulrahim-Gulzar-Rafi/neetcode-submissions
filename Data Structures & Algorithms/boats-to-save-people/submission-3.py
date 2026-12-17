class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        mp = {}
        for i in people:
            if i not in mp:
                mp[i] = 1
            else:
                mp[i] = mp[i] + 1

        boats = 0
        for i in people:
            while i in mp and mp[i] > 0:
                target = limit - i
                while target >= 0:
                    if target in mp:
                        if (target == i and mp[target] > 1) or target != i:
                            break
                    target -= 1
                boats += 1
                if target in mp:
                    mp[target] -= 1
                    if mp[target] == 0:
                        mp.pop(target)
                if i in mp:
                    mp[i] -= 1
                    if mp[i] == 0:
                        mp.pop(i)
        return boats



        