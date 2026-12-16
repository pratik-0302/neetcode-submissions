class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = dict()
        for i in range(len(numbers)):
            comp = target-numbers[i]
            if comp in seen:
                return [seen[comp],i+1]
            seen[numbers[i]] = i+1
        
            
        