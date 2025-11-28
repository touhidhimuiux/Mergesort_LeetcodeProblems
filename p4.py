class Solution:
    def sortArray(self, nums):
        n = len(nums)
        temp = [0] * n  # buffer reused
        self._mergeSort(nums, temp, 0, n - 1)
        return nums

    def _mergeSort(self, nums, temp, l, r):
        if l >= r: return
        m = (l + r) // 2
        self._mergeSort(nums, temp, l, m)
        self._mergeSort(nums, temp, m + 1, r)
        for i in range(l, r + 1): temp[i] = nums[i]
        i, j, k = l, m + 1, l
        while i <= m and j <= r:
            if temp[i] <= temp[j]: nums[k] = temp[i]; i += 1
            else: nums[k] = temp[j]; j += 1
            k += 1
        while i <= m: nums[k] = temp[i]; i += 1; k += 1


# --- Test ---
s = Solution()
arr1 =[5,2,3,1]
print(s.sortArray(arr1))  # [1,2,3,5]

