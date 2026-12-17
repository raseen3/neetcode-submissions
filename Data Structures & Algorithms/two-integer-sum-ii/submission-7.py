class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n1 = 0
        n2 = len(numbers) - 1
        while numbers[n1] + numbers[n2] != target and n2 > n1:
            if numbers[n1] + numbers[n2] > target:
                n2 -= 1
            if numbers[n1] + numbers[n2] < target:
                n1 += 1
        return [n1+1,n2+1]
