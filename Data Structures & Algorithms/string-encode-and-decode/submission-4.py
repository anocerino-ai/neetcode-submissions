class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for word in strs:
            encoded_str += f"{len(word)}#{word}" 
        print(encoded_str)
        return encoded_str
    def decode(self, s: str) -> List[str]:
        idx = 0 
        decoded_str = []
        nums_char = []
        while idx < len(s):
            if s[idx] != "#":
                nums_char.append(s[idx])
                idx += 1
            else:
                start_ptr = idx + 1
                end_ptr = start_ptr + int("".join(nums_char))
                decoded_str.append(s[start_ptr:end_ptr])
                nums_char = []
                idx = end_ptr
        return decoded_str
