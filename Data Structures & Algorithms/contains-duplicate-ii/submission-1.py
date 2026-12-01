from collections import defaultdict
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        non_duplicates = defaultdict(list)
        for i,num in enumerate(nums) : 
            if num not in non_duplicates : 
                non_duplicates[num].append(i)
            else : 
                if abs(i - non_duplicates[num][-1]) <= k :
                    return True
                else : 
                    non_duplicates[num].append(i)
        return False