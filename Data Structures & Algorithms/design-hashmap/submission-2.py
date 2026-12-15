mod = 1000

class MyHashMap:
    mp: list

    def __init__(self):
        self.mp = [[] for i in range(mod)]

    def put(self, key: int, value: int) -> None:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            for i in self.mp[mod_key]:
                if key == i[0]:
                    i[1] = value
                    return
        pair = [key,value]
        self.mp[mod_key].append(pair)
        

    def get(self, key: int) -> int:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            for i in self.mp[mod_key]:
                if key == i[0]:
                    return i[1]
        return -1

        
    def remove(self, key: int) -> None:
        mod_key = key % mod
        if len(self.mp[mod_key]) > 0:
            index = 0
            for i in self.mp[mod_key]:
                if key == i[0]:
                    del self.mp[mod_key][index]
                    break
                index += 1


        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)