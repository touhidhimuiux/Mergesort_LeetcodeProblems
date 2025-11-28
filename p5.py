class Solution:
    def countSmaller(self, nums):
        n = len(nums)
        counts = [0] * n
        indexed = [(v, i) for i, v in enumerate(nums)]

        def mergeSort(arr):
            if len(arr) <= 1: 
                return arr
            mid = len(arr) // 2
            left = mergeSort(arr[:mid])
            right = mergeSort(arr[mid:])
            res = []
            j = 0 
            i = 0
            while i < len(left) or j < len(right):
                if i == len(left):
                    res.append(right[j])
                    j += 1
                elif j == len(right):
                    counts[left[i][1]] += j
                    res.append(left[i])
                    i += 1
                elif left[i][0] <= right[j][0]:
                    counts[left[i][1]] += j
                    res.append(left[i])
                    i += 1
                else:
                    res.append(right[j])
                    j += 1
            return res

        mergeSort(indexed)
        return counts

# --- Test ---
s = Solution()
print(s.countSmaller([5,2,6,1]))      # Output: [2,1,1,0]
