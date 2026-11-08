from collections import defaultdict
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = defaultdict(int)

        for num in nums:
            nums_dict[num] += 1

        sorted_nums_list = sorted(nums_dict.items(), key=lambda x:x[1], reverse=True)

        return [num_tuple[0] for num_tuple in sorted_nums_list[:k]]