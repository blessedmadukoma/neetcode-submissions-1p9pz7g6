class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # initialize a new general list
        anagrams = List[str]

        # if strs.length is empty or contains [""]:
        #     return the new general list with [""] inside

        if len(strs) < 1:
            return anagrams

        # initialize a dict to store key (str) and value (list of strs):
            # key: the sorted chars phrases (signature)
            # value: "list" of the original phrases that have the same signature
            # example: {"act": ["act", "cat"], "aht": ["hat"], "opts": ["stop", "pots"]}
        
        anagrams_dict: Dict[str, List[str]] = {}

        # for each "word":
            # compute the signature i.e. sort
            # check if the signature exists in the dict key:
                # if it does: add the original word to the values List
                # else: create a new key, add the original word to its value List

        for word in strs:
            sorted_chars = sorted(word)
            sorted_word = "".join(sorted_chars)

            if sorted_word in anagrams_dict.keys():
                anagrams_dict[sorted_word].append(word)
            else:
                anagrams_dict[sorted_word] = [word]
        
        # add the values (which are the list of words) to the general list
        return list(anagrams_dict.values())