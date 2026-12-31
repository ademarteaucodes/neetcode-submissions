class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        char_to_idx = {}

        for i, c in enumerate(order):
            char_to_idx[c] = i
        
        for i in range(len(words) - 1):
            for j in range(len(words[i])):
                if j == len(words[i + 1]):
                    return False
                c_i, c_j = words[i][j], words[i + 1][j]
                if char_to_idx[c_i] == char_to_idx[c_j]:
                    continue
                if char_to_idx[c_i] < char_to_idx[c_j]:
                    break
                else:
                    return False
            
        return True