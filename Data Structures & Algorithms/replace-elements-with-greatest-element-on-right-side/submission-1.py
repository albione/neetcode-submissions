class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        rightMax = -1
        newarr = [0] * len(arr)
        for i in range(len(arr) - 1, -1, -1):
            newarr[i] = rightMax
            rightMax = max(arr[i], rightMax)

        return newarr