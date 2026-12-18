def solve(a,b):
    if b==0:
        return 1
    p = solve(a, b // 2)

    if b%2 ==0:
        return p * p
    else:
        return a * p* p
class Solution:
    # @param A : integer
    # @param B : integer
     # @return an long
    def power(self, A, B):
        if A == 1:
            return 1
        return solve (A,B)


def solve(A,B,index,count):
    if len(A) == index:
        return [0] * count

    if A[index] == B:
        result = solve(A, B, index+1, count+1)
        result[count] = index
        return result
    return solve(A, B, index +1, count)

class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return a list of integers
    def allIndices(self, A, B):

        index =0 
        count = 0

        return solve(A, B, index, count)


class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def LastIndex(self, A, B):

        def last(index):

            if index == -1 :
                return -1
            
            if A[index] == B:
                return index
            
            return last(index-1)

        return last(len(A)-1)


class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def FirstIndex(self, A, B):
        def first(index):

            if len(A) == index:
                return -1

            if A[index] == B:
                return index
            return first(index +1)

        return first(0)


class Solution:
    # @param A : list of integers
    # @return an integer
    def getMax(self, A):

        def get(index, m):

            if len(A) == index:
                return m

            m = max(m, A[index])

            return get(index+1, m)


        return get(0, float("-inf"))
        


class Solution:
    # @param A : string
    # @return an integer
    def solve(self, A):

        def pallindrome(left, right):

            if left >= right:
                return 1

            if A[left] != A[right]:
                return 0

            return pallindrome(left+1, right-1)
        
        return pallindrome(0, len(A)-1)


class Solution:
    # @param A : integer
    # @return an integer
    def solve(self, A):

        def magic(a, s):

            if a < 10:
                if (A-1) % 9 == 0 and (s+a-1) % 9 ==0:
                    return 1
                else:
                    return 0

            s += a%10
            return magic(a//10, s)



        return magic(A, 0)
class Solution:
    def towerOfHanoi(self, A):

        ans = []

        def hanoi(n, source, helper, destination):

            if n == 0:
                return

            # Move n-1 disks from source to helper
            hanoi(n - 1, source, destination, helper)

            # Move nth disk from source to destination
            ans.append([n, source, destination])

            # Move n-1 disks from helper to destination
            hanoi(n - 1, helper, source, destination)

        hanoi(A, 1, 2, 3)

        return ans



# ADVANCE RECURSION I.E BACKTRACKING

class Solution:
	# @param A : integer
	# @return a list of strings
	def generateParenthesis(self, A):
        result = []

        def backtrack(current,open_curent, close_current):

            if len(current) == 2 *A:
                result.append(current)
                return

            if open_curent < A:
                backtrack(
                    current + "(",
                    open_curent+1,
                    close_current
                )

            if close_current < open_curent:
                backtrack(
                    current + ")",
                    open_curent,
                    close_current +1
                )

        backtrack("",0,0)


        return result 
class Solution:
	# @param A : list of integers
	# @return a list of list of integers
	def permute(self, A):

        result = []
        path = []
        used = [False] * len(A)

        def backtrack():

            if len(path) == len(A):
                result.append(path.copy())

            for i in range(len(A)):

                if used[i] == True:
                    continue

                path.append(A[i])
                used[i] = True

                backtrack()

                path.pop()
                used[i] = False

        backtrack()

        return result


class Solution:
    # @param A : list of integers
	# @return a list of list of integers
    def subsets(self, A):
        results = []
        path = []

        def backtrack(index):

            if index == len(A):
                results.append(path.copy())
                return

            path.append(A[index])
            backtrack(index + 1)
            path.pop()
            backtrack(index + 1)

        backtrack(0)

        return results




class Solution:
    # @param A : integer
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        row = ["0"]

        def backtrack(index):
            if (index + 1) == A:
                return

            path = []
            chk = list(row[-1])

            for j in range(len(chk)):
                if chk[j] == "0":
                    path.append("01")
                elif chk[j] == "1":
                    path.append("10")

            row.append("".join(path))
            backtrack(index + 1)

        backtrack(0)

        result = list(row[-1])
        return int(result[B])

class Solution:
    # @param A : integer
    # @param B : integer
    # @return an integer
    def solve(self, A, B):


        def backtrack(row, index):

            if row == 1:
                return 0

            parent = backtrack(row -1, index // 2)

            if index % 2 == 0:
                return parent
            
            return 1- parent

        
        return backtrack(A, B)

        class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def SubsetSum(self, A, B):

        def backtrack(index, sum1):

            if sum1 == B:
                return 1

            if index == len(A):
                return 0

            result = backtrack(index + 1, sum1 + A[index])

            if result == 1:
                return 1

            result = backtrack(index + 1, sum1)

            if result == 1:
                return 1

            return 0

        return backtrack(0, 0)
        