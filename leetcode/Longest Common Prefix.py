from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:  # Handle empty list
            return ""
        
        common = ""
        for i in range(len(strs[0])):  # Use strs, not list
            char = strs[0][i]
            for word in strs[1:]:
                if i >= len(word) or word[i] != char:
                    return common  # Return when mismatch found
            common += char  # Add char if all words matched
        
        return common