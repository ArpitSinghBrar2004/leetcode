class Solution:
    def romanToInt(self, s: str) -> int:
        # Step 1: Create a dictionary to store Roman numeral values
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0  # This will store our final answer
        
        # Step 2: Loop through all characters EXCEPT the last one
        for i in range(len(s) - 1):
            # Compare current character with next character
            if roman[s[i]] < roman[s[i + 1]]:
                total -= roman[s[i]]  # Subtract if smaller (subtraction case)
            else:
                total += roman[s[i]]  # Add if larger or equal (normal case)
        
        # Step 3: Always add the last character
        total += roman[s[-1]]
        return total