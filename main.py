from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
  num_dictionary = {}
  for i, num in enumerate(nums):
    complement = target - num
    if complement in num_dictionary:
      return [num_dictionary[complement], i]
    num_dictionary[num] = i
  return []


