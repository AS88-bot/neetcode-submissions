class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def find_first(nums,target):
            left = 0
            right = len(nums) - 1
            ans = -1

            while left <= right:
                mid = (left + right) // 2

                if target == nums[mid]:
                    ans = mid
                    right = mid - 1

                elif target > nums[mid]:
                    left = mid + 1
                
                else:
                    right = mid - 1
            
            return ans

        def find_last(nums,target):
            left = 0
            right = len(nums) - 1
            ans = -1

            while left <= right:
                mid = (left + right) // 2

                if target == nums[mid]:
                    ans = mid
                    left = mid + 1

                elif target > nums[mid]:
                    left = mid + 1

                else:
                    right = mid - 1
            return ans

        first = find_first(nums,target)
        last = find_last(nums,target)

        return[first,last]

            