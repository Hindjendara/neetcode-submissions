class Solution:
    def getkey(self, word: str)-> tuple: 
        count = [0] * 26 
        for c in word: 
            count[ord(c)-ord("a")]+= 1
        return tuple(count)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs: 
            key = self.getkey(word)
            if key not in groups: 
                groups[key]=[]
            groups[key].append(word)
        return list(groups.values())
        



        