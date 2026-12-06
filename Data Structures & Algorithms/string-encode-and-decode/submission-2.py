class Solution:

    def encode(self, strs: List[str]) -> str:
        final_str = ""
        for i, single_str in enumerate(strs):
            final_str = final_str + str(len(single_str)) + "#" + single_str
        print(final_str)
        return final_str
    
    def decode(self, s: str) -> List[str]:
        i=0
        strs = []
        while i < len(s):
            num_str = ""
            while s[i] != '#':
                num_str += s[i]
                i+=1
            print(num_str)
            curr_length = int(num_str)
            i+=1
            single_str = s[i:i+curr_length]
            strs.append(single_str)
            i+=curr_length
        return strs


