
mod = 5000

class MyHashSet:
    mp: list

    def __init__(self):
        self.mp = [[] for i in range(mod)]

    def add(self, key: int) -> None:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            if key in self.mp[mod_key]:
                return
        self.mp[mod_key].append(key)
        
    def remove(self, key: int) -> None:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            index = 0
            for i in self.mp[mod_key]:
                if key == i:
                    del self.mp[mod_key][index]
                    break
                index += 1

    def contains(self, key: int) -> bool:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            if key in self.mp[mod_key]:
                return True
        return False

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)