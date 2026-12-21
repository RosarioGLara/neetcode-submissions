from collections import defaultdict
class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        alpha_dict = {alphabet[i]:i for i in range(26)}
        freqs = defaultdict(list)
        for i in strs:
            arr =  [0] * 26
            for c in i:
                arr[alpha_dict[c]] += 1
            freqs[str(arr)].append(i)
        
        return list(freqs.values())