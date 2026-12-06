class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_prod = 0
        zero_count = 0
        result = []
        for i, num in enumerate(nums):
            if total_prod == 0 and num != 0:
                total_prod = num
            elif num != 0:
                total_prod *= num
            if num == 0:
                zero_count += 1
           

        for num in nums:
            if zero_count >=2:
                result = [0] * len(nums)
                break
            if zero_count == 1 and num != 0:
                result.append(0)
            elif num == 0:
                result.append(total_prod)
            else:
                result.append(int(total_prod/num))
        return result