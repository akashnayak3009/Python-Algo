class UserQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
        self
        

    def push(self, x: int) -> None:
        self.stack1.append(x)


    def pop(self) -> int:
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        
        if not self.stack2:
            return -1

        return self.stack2.pop()

    def peek(self) -> int:
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        
        if not self.stack2:
            return -1

        return self.stack2[-1]

    def empty(self) -> bool:
        return not self.stack1 and not self.stack2

# Your UserQueue object will be instantiated and called as such:
# obj = UserQueue()
# obj.push(x)
# param2 = obj.pop()
# param3 = obj.peek()
# param4 = obj.empty()


from collections import deque
class Solution:
	# @param A : tuple of integers
	# @param B : integer
	# @return a list of integers
	def slidingMaximum(self, A, B):

        dq = deque()
        result = []

        for i in range(len(A)):

            window_start = i -B + 1

            while dq and dq[0] < window_start:
                dq.popleft()

            while dq and A[dq[-1]] < A[i]:
                dq.pop()

            dq.append(i)


            if i >= B -1:
                result.append(A[dq[0]])
        return result

from collections import deque
class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):

        MOD = 10 **9 + 7

        result = []
        dqMax = deque()
        dqMin = deque()

        for i in range(len(A)):

            #Find the maximum of the subarray

            window_start = i - B + 1

            while dqMax and dqMax[0] < window_start:
                dqMax.popleft()

            while dqMax and A[dqMax[-1]] < A[i]:
                dqMax.pop()

            dqMax.append(i)


            # Find the minimum of the subarray

            while dqMin and dqMin[0] < window_start:
                dqMin.popleft()

            while dqMin and A[dqMin[-1]] > A[i]:
                dqMin.pop()

            dqMin.append(i)

            if i >= B - 1:
                result.append(A[dqMax[0]] + A[dqMin[0]]) 

        
        r = sum(result)

        return r % MOD
        
class Solution:
    # @param A : integer
    # @return a list of integers
    def solve(self, A):

        queue = [1, 2, 3]
        result = []


        while A > 0:

            i = 1

            while i <= 3:
                curr = queue[0] * 10 + i
                queue.append(curr)
                i +=1
            result.append(queue[0])
            queue.pop(0)
            A -= 1

        return result

        
from collections import deque
class Solution:
    # @param A : string
    # @return a strings
    def solve(self, A):

        dq = deque()
        result = []
        freq = {}

        for ch in A:
            freq[ch] = freq.get(ch, 0) + 1
            dq.append(ch)

            while dq and freq[dq[0]] > 1:
                dq.popleft()

            if dq:
                result.append(dq[0])
            else:
                result.append("#")

        return ''.join(result)

