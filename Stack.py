class Solution:
    # @param A : integer
    # @param B : integer
    # @param C : list of integers
    # @return an integer
    def solve(self, A, B, C):

        result = []
        result.append(B)

        for i in range(A):

            if C[i] > 0:
                result.append(C[i])
            else:
                result.pop()

        return result.pop()

class Solution:
	# @param A : list of strings
	# @return an integer
	def evalRPN(self, A):
        stack = []

        for ch in A:
            if  ch.isdigit():
                stack.append(int(ch))

            else:
                b = stack.pop()
                a = stack.pop()


                if ch == '+':
                    result = a + b

                if ch == '-':
                    result = a - b

                if ch == '/':
                    result = int(a/b)
                
                if ch == '*':
                    result = a * b 

                stack.append(result)

        return stack[-1]
                    

class Solution:
	# @param A : list of integers
	# @return a list of integers
	def prevSmaller(self, A):

        stack = []
        result = []
        
        for num in A:

            while stack and stack[-1] >= num:
                stack.pop()

            if stack:
                result.append(stack[-1])
            else:
                result.append(-1)
            stack.append(num)
        return result





class Solution:
    # @param A : string
    # @return an integer
    def solve(self, A):

        stack = []

        mapping = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        for ch in A:

            if ch in '({[':
                stack.append(ch)

            else:

                if not stack:
                    return 0

                top = stack.pop()

                if top != mapping[ch]:
                    return 0


        if len(stack) == 0:
            return 1
        else:
            return 0 



class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = []
    
    # @param x, an integer
    # @return nothing
    def push(self, x):
        self.stack.append(x)
        # Check the min value

        if len(self.minVal) == 0:
            self.minVal.append(x)
        else:
            if x < self.minVal[-1]:
                self.minVal.append(x)
            else:
                self.minVal.append(self.minVal[-1])


    # @return nothing
    def pop(self):
        if len(self.stack) == 0:
            return -1
        self.stack.pop()
        self.minVal.pop()
        

    # @return an integer
    def top(self):
        if len(self.stack) == 0:
            return -1
        return self.stack[-1]
        

    # @return an integer
    def getMin(self):
        if len(self.stack) == 0:
            return -1

        return self.minVal[-1]




class Solution:
    # @param A : list of integers
    # @return a list of integers
    def nextGreater(self, A):
        stack = []
        result = []

        for i in range(len(A)-1,-1,-1):
            while stack and stack[-1] <= A[i]:
                stack.pop()

            if stack:
                result.append(stack[-1])
            else:
                result.append(-1)

            stack.append(A[i])
        return reversed(result)
class Solution:
    # @param A : string
    # @return a strings
    def solve(self, A):

        stack = []

        for ch in A:
            if len(stack) and  ch == stack[-1]:
                stack.pop()
            else:
                stack.append(ch)
        
        return ''.join(stack)
class Solution:
    # @param A : list of integers
    # @return a list of integers
    def solve(self, A):
        stack = []
        result = []


        for num in A:
    
            while len(result) and result[-1] >= num:
                stack.append(result.pop())

            result.append(num)
      
            while len(stack) and stack[-1] >= result[-1]:
                result.append(stack.pop())

        return result

    class Solution:
	# @param A : list of integers
	# @return an integer
	def largestRectangleArea(self, A):

        stacks = []

        max_area =0

        A.append(0)


        for i in range(len(A)):

            while stacks and  A[stacks[-1]] > A[i]:

                height = A[stacks.pop()]

                if stacks:
                    width = i - stacks[-1] - 1
                else:
                    width = i
                
                area = height * width

                max_area = max(max_area, area)

            stacks.append(i)

        return max_area

class Solution:
    def solve(self, A):

        MOD = 10**9 + 7
        n = len(A)

        prev_greater = [-1] * n
        next_greater = [n] * n

        prev_smaller = [-1] * n
        next_smaller = [n] * n

        stack = []

        # Previous Greater Element
        for i in range(n):
            while stack and A[stack[-1]] <= A[i]:
                stack.pop()

            if stack:
                prev_greater[i] = stack[-1]

            stack.append(i)

        stack = []

        # Next Greater or Equal Element
        for i in range(n - 1, -1, -1):
            while stack and A[stack[-1]] < A[i]:
                stack.pop()

            if stack:
                next_greater[i] = stack[-1]

            stack.append(i)

        stack = []

        # Previous Smaller Element
        for i in range(n):
            while stack and A[stack[-1]] >= A[i]:
                stack.pop()

            if stack:
                prev_smaller[i] = stack[-1]

            stack.append(i)

        stack = []

        # Next Smaller or Equal Element
        for i in range(n - 1, -1, -1):
            while stack and A[stack[-1]] > A[i]:
                stack.pop()

            if stack:
                next_smaller[i] = stack[-1]

            stack.append(i)

        max_sum = 0
        min_sum = 0

        for i in range(n):

            left = i - prev_greater[i]
            right = next_greater[i] - i

            max_sum += A[i] * left * right

            left = i - prev_smaller[i]
            right = next_smaller[i] - i

            min_sum += A[i] * left * right

        return (max_sum - min_sum) % MOD


class Solution:
    def solve(self, A, B):

        def get_signs(s):

            stack = [1]
            signs = {}

            sign = 1

            for ch in s:

                if ch == '+':
                    sign = 1

                elif ch == '-':
                    sign = -1

                elif ch == '(':
                    stack.append(stack[-1] * sign)
                    sign = 1

                elif ch == ')':
                    stack.pop()

                elif ch.isalpha():
                    signs[ch] = stack[-1] * sign
                    sign = 1

            return signs

        return 1 if get_signs(A) == get_signs(B) else 0

class Solution:
    def maximalRectangle(self, A):

        n = len(A)
        m = len(A[0])

        heights = [0] * m
        max_area = 0

        for i in range(n):

            # Step 1: Build histogram heights
            for j in range(m):

                if A[i][j] == 1:
                    heights[j] += 1
                else:
                    heights[j] = 0

            # Step 2: Find largest rectangle in histogram
            stack = []

            for j in range(m + 1):

                curr_height = heights[j] if j < m else 0

                while stack and heights[stack[-1]] > curr_height:

                    height = heights[stack.pop()]

                    if stack:
                        width = j - stack[-1] - 1
                    else:
                        width = j

                    area = height * width

                    max_area = max(max_area, area)

                stack.append(j)

        return max_area
