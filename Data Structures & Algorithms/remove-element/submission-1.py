class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        """
        The idea is I have two pointers, lp (writer) and rp (scanner):
            - The scanner pointer scans the entire array.
            - Whenever the scanner pointer finds an element that is not equal to the value to be removed, 
                I copy it to the position pointed by the writer pointer, and then move the writer pointer one step forward.
            - If the scanner pointer sees the value, I skip it (scanner moves forward, writer stays).
        """
        
        lp = 0
        rp = 0
        print(f"Original list: {nums}, k: {len(nums)}")
        
        for rp in range(len(nums)):
            if nums[rp] != val:
                nums[lp] = nums[rp]
                lp+=1
        
        print(f"final list: {nums}, k: {lp}")
        return lp