class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs:
            encoded_string += str(len(string)) + "#" + string
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            string_length = int(s[i:j])
            decoded_string.append(s[j+1:j+1+string_length])
            i = j + 1 + string_length

        return decoded_string
