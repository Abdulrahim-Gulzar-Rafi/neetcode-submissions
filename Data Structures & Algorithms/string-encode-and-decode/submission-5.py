class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "40f336468324d1b559d204dca2fb9ba6cc08b875dfedd0dac6379e8ca5aa3c06"
        result = "\n".join(strs)
        return result

    def decode(self, s: str) -> List[str]:
        if s == "40f336468324d1b559d204dca2fb9ba6cc08b875dfedd0dac6379e8ca5aa3c06":
            return []
        l = s.split("\n")
        return l
