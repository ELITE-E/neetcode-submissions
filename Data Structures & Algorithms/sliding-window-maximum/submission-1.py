class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #Some facts 
        #drop sth on left ,add sth on right 
        #track max / k and put inside res 
        #move the window 1 position/time
        #

        result  = []
        #deque (pronounced "deck," short for double-ended queue) is a data structure that lets you
        #insert, remove, and peek at elements from both the front and the back.
        q = collections.deque()
        l = r = 0

        while r < len(nums):#while r pointer still in bounds 
            #bounds check :
            #while q isnt empty and the top most val /right most val less than incoming val  
            while q and nums[q[-1]] < nums[r]:
                q.pop() # we remove values from the deque
            #Only then are we to add vals     
            q.append(r)

            #remove left val from window 
            if l > q[0]:
                q.popleft()

            if (r + 1) >= k :#chack if our window is size of K
                result.append(nums[q[0]]) #append the value

                l += 1
            r += 1

        return result