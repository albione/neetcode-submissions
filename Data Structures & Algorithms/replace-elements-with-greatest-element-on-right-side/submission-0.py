class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max = 0
        newarr = []
        for i in range(len(arr)):
            if i == len(arr)-1:
                newarr.append(-1)
                break

            for j in range(i+1, len(arr)):
                if max < arr[j]:
                    max = arr[j]
            
            newarr.append(max)
            
            max = 0

        return newarr