class Solution:
    def romanToInt(self, s: str) -> int:
        # Dictionary of Roman numerals and their integer values
        roman_values = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 
            'C': 100, 'D': 500, 'M': 1000
        }

        total = 0
        
        # Loop through the string s, comparing each character with the next
        for i in range(len(s)):
            # If this numeral is smaller than the next one, subtract its value
            if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
                total -= roman_values[s[i]]
            else:
                # Otherwise, add its value
                total += roman_values[s[i]]
        
        return total



