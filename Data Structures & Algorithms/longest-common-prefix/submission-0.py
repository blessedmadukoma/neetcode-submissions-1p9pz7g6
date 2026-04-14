class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # return f"strs length: {len(strs)}, first word length: {len(strs[0])}"
        if len(strs) < 1 or len(strs[0]) < 1:
            return ""

        common_prefix = []
        
        for chars in zip(*strs):
            leader = chars[0]
            if all(c == chars[0] for c in chars):
                print("yes")
                common_prefix.append(leader)
            else:
                print("nop")
                break

        longest_common_prefix = "".join(common_prefix)
        return longest_common_prefix