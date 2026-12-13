# Do not write code to include libraries, main() function or accept any input from the console.
# Initialization code is already written and hidden from you. Do not write code for it again.
class Solution:
    # @param A : integer
    # @param B : integer
    # @param C : integer
    # @return an integer
    def pow(self, A, B, C):

        def solve(a,b,c):

            if b == 0:
                return 1 % c
            
            p = solve(a, b//2, c)

            p = (p * p) % c

            if b % 2 == 1:
                p =(p * (a % c)) % c

            return p

        return solve(A,B,C)


class Solution:
    # @param A : integer
    # @param B : integer
    # @return an integer
    def gcd(self, A, B):

        if A == 0:
            return B

        if B == 0:
            return A

        def solve(a,b):

            if b ==0:
                return a

            return solve(b, a%b)

        return solve(A,B)

class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):

        arr = [0]*B
        count = 0

        for i in range(0, len(A)):

            r = A[i] % B

            complement =  (B-r) % B
            count += arr[complement]

            arr[r] +=1

        return count % (10 ** 9 + 7)

def gcd(a,b):
    if b == 0:
        return a

    while b:
        a, b = b, a % b

    return a

class Solution:
	# @param A : integer
	# @param B : integer
	# @return an integer
	def cpFact(self, A, B):

         condition = 1
         r = 1

         while condition <= A:
            if A % condition == 0 and gcd(condition, B) == 1:
                r = max(r, condition)
            
            condition +=1

         return r

class Solution:
    # @param A : list of integers
    # @return an integer
    def solve(self, A):
        n = len(A)
        prefix = [0] * n
        suffix = [0] *n

        prefix[0] = A[0]
        suffix[n-1] = A[n-1]

        for i in range(1, n):
            prefix[i] = gcd(prefix[i-1], A[i])

        for i in range(n-2,-1,-1):
            suffix[i] = gcd(suffix[i+1] , A[i])

        ans= suffix[1]

        ans = max(ans, prefix[n-2])

        for i in range(1,n-1):
            ans = max(ans, gcd(prefix[i-1], suffix[i+1]))

        return ans



class Solution:
    # @param A : integer
    # @param B : integer
    # @param C : integer
    # @return an integer
    def solve(self, A, B, C):

        count = 0

        while A > 0:
            if A % B == 0 and A % C ==0:
                count +=1

            A -= 1

        return count

class Solution:
    # @param A : integer
    # @param B : integer
    # @param C : integer
    # @return an integer
    def solve(self, A, B, C):

        lcm = (B // gcd(B,C)) * C

        return A // lcm



class Solution:
    # @param A : list of integers
    # @return an integer
    def solve(self, A):
        MOD = 10**9 + 7
        MAX = 1000

        freq = [0] * (MAX + 1)

        for x in A:
            freq[x] += 1

        ans = 0

        for i in range(1, MAX + 1):
            if freq[i] == 0:
                continue

            for j in range(1, MAX + 1):
                if freq[j] == 0:
                    continue

                ans += (i % j) * freq[i] * freq[j]
                ans %= MOD

        return ans



class Solution:
    # @param A : integer
    # @return a list of integers
    def solve(self, A):

        is_prime = [True] * (A+1)

        is_prime[0] = False
        is_prime[1] = False

        i = 2

        while i * i <= A:

            if is_prime[i]:

                for j in range(i*i, A+1, i):
                    is_prime[j] = False

            i +=1

        result = []

        for i in range(2, A+1):
            if is_prime[i]:
                result.append(i)
        
        return result


class Solution:
    # @param A : integer
    # @param B : integer
    # @param C : integer
    # @return an integer
    def solve(self, A, B, C):

        if B > A:
            return 0

        numerator = 1
        denominator = 1

        for i in range(1, B+1):

            denominator *= i

            numerator *= A-i+1


        result = numerator // denominator

        return result % C
class Solution:
	# @param A : integer
	# @return a list of integers
	def primesum(self, A):
        result = []

        i = 2 

        is_prime = [True] * (A+1)
        is_prime[0] = False
        is_prime[1] = False
        while i * i <= A:

            if is_prime[i]:

                for j in range(i*i, A+1, i):
                    is_prime[j] = False

            i +=1

        freq = {}
        for k in range(2, A + 1):

            if is_prime[k]:
                l = A - k
                if is_prime[l]:
                    if k + l  == A:
                        return [k, l]
                        
        return []
         
class Solution:
    # @param A : integer
    # @return an integer
    def solve(self, A):
        
        i = 0 
        count = 0

        while i <= A:

            num = i

            while num >=1:

                r = num % 10
                if r == 1:
                    count +=1
                num = num // 10

            i += 1

        return count


class Solution:
      # @param A : integer
    # @return an integer
    def solve(self, A):
        
        factor = 1
        count = 0

        while factor <= A:

            lower = A % factor 
            digit = (A // factor) % 10
            higher = A // (factor * 10)

            if digit == 0:
                count += higher * factor
            elif digit == 1:
                count += higher *factor + lower + 1
            else:
                count += (higher +1) * factor

            factor *= 10

        return count



class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        l = 0
        r = len(A) -1

        count = 0

        while l < r:

            current_sum = A[l] + A[r]

            if current_sum == B:

                if A[l] == A[r]:
                    n = r - l +1

                    count += (n*(n-1))//2
                    break

                left_count = 1

                while l + 1 < r and A[l] == A[l+1]:
                    left_count +=1
                    l +=1
                
                right_count = 1
                while r - 1 > l and A[r] == A[r-1]:
                    right_count +=1
                    r -= 1

                count += left_count * right_count
                
                l += 1
                r -= 1
                
                

            elif current_sum > B:
                r -= 1

            else:
                l +=1

        return count % (10**9+7)


class Solution:
    # @param A : integer
    # @param B : list of integers
    # @return an integer
    def solve(self, A, B):

        b = sorted(B)
        l = 0
        r = len(B) - 1

        while l < r:
            curr_sum = b[l] + b[r]

            if curr_sum == A:
                return 1

            elif curr_sum > A:
                r -= 1
            elif curr_sum < A:
                l +=1

        return 0
class Solution:
    # @param A : list of integers
    # @return a list of integers
    def solve(self, A):
        result = []

        for num in A:
            result.append(count_divisiors(num))
        return result


def count_divisiors(n):
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            count +=1 
    return count


class Solution:
    # @param A : list of integers
    # @return a list of integers
    def solve(self, A):
        result = []

        for num in A:
            result.append(count_divisiors(num))
        return result


def count_divisiors(n):
    count = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            if n == i * i:
                count +=1
            else:
                count +=2
        i += 1
    return count




class Solution:
    # @param A : list of integers
    # @return a list of integers
    def solve(self, A):
        max_num = max(A)

        count_divisors = [0] * (max_num + 1 )

        for i in range(1, max_num +1 ):
            for j in range(i, max_num +1, i):
                count_divisors[j] += 1

        result = []
        for num in A:
            result.append(count_divisors[num])

        return result
class Solution:
    # @param A : integer
    # @return a list of list of integers
    def solve(self, A):

        result = [[0] * (A) for _ in range(A)]


        for i in range(A):
            for j in range(min(i,A) + 1):

                if j == 0 or i == j:
                    result[i][j] = 1

                else:

                    result[i][j] = (
                        result[i-1][j-1] +
                        result[i-1][j]
                    ) % (10**9 + 7)

        return result
class Solution:
	# @param A : list of integers
	# @param B : integer
	# @return an integer
	def threeSumClosest(self, A, B):

        A.sort()

        s1 = sum(A[:3])

        if s1 == B:
            return B

        nearest = s1

        for i in range(len(A) - 2):
            left = i + 1
            right = len(A) - 1

            while left < right:

                curr_sum = A[i] + A[left] + A[right]

                if abs(nearest - B) > abs(curr_sum - B):
                    nearest = curr_sum

                if curr_sum == B:
                    return B
                elif curr_sum < B:
                    left +=1
                elif curr_sum > B:
                    right -=1
            

        return nearest
class Solution:
    # @param A : integer
    # @return an integer
    # def solve(self, A):

    #     count = 0
    #     curr_sum = 0
    #     prev_sum = 1

    #     for i in range(1, A+1):

    #         curr_sum += i
        
    #         while curr_sum > A:
    #             curr_sum -= prev_sum
    #             prev_sum += 1

    #         if curr_sum == A or i == A:
    #             count +=1


    #     return count 
    def solve(self, A):
        count = 0 
        i = 1

        while i * i <= A:

            if A % i == 0:

                if i % 2 == 1:
                    count += 1

                other = A // i

                if other != i and other % 2 == 1:
                    count +=1


            i +=1

        return count

class Solution:
    # @param A : list of integers
    # @param B : list of integers
    # @param C : integer
    # @return a list of integers
    def solve(self, A, B, C):

        nearest = float("inf")
        r = None
        l = None

        for i in range(len(A)):
            for j in range(len(B)):

                curr_sum = A[i] + B[j]

                if curr_sum == C:
                    return [A[i], B[j]]

                if abs(nearest - C) > abs(curr_sum - C):
                    nearest = curr_sum
                    c = r
                    d = l
                    r = A[i]
                    l = B[j]

                    

        return [r,l]



class Solution:
    # @param A : list of integers
    # @param B : list of integers
    # @param C : integer
    # @return a list of integers
    def solve(self, A, B, C):

        nearest = float("inf")
        best_i = float("inf")
        best_j = float("inf")

        left = 0
        right = len(B) - 1

        while left < len(A) and right >= 0:

            curr_sum = A[left] + B[right]

            if curr_sum == C:
                return [A[left], B[right]]

            diff = abs(curr_sum - C)

            if (diff < nearest or
                (diff == nearest and left < best_i) or
                (diff == nearest and left == best_i and right < best_j)):

                nearest = diff
                best_i = left
                best_j = right

            if curr_sum > C:
                right -= 1

            elif curr_sum < C:
                left += 1

        return [A[best_i], B[best_j]]




class Solution:
    # @param A : integer
    # @return an integer
    def solve(self, A):
        isPrime = [True] * (A + 1)

        isPrime[0] = False
        isPrime[1] = False
        i = 2

        while i * i <= A:
            if isPrime[i]:
                for j in range(i * i, A + 1, i):
                    isPrime[j] = False
            i += 1

        count = 0
        new_result = [0] * (A + 1)
        new_result[0] = 0
        new_result[1] = 0

        for k in range(2, A + 1):
            if isPrime[k]:
                for n in range(k, A + 1, k):
                    new_result[n] += 1

        for m in range(2, A + 1):
            if new_result[m] == 2:
                count += 1

        return count

class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        count = 0
        left = 0
        right = len(A) - 1

        while left < right:
            multiply = A[left] * A[right]

            if multiply < B:
                count += (abs(right - left) * 2)
                left += 1
            elif multiply >= B:
                right -= 1

        for num in A:
            if num * num < B:
                count += 1

        return count % (10 ** 9 + 7)


class Solution:
	# @param A : integer
	# @return a strings
	def convertToTitle(self, A):

        result = ''
        while A > 0:

            A -= 1

            remainder = A % 26

            character = chr(ord("A") + remainder)

            result += character

            A = A // 26

        return result[::-1]
class Solution:
	# @param A : string
	# @return an integer
	def findRank(self, A):
        MOD = 10 ** 9 + 7

        n = len(A)

        fact = [1] * (n + 1)

        for i in range(1,n+1):
            fact[i] = (fact[i-1] * i) % MOD

        rank = 1

        for i in range(n):
            count = 0
            for j in range(i +1, n):
                if A[i] > A[j]:
                    count +=1

            contribution = count * fact[n-i-1]

            rank = (contribution + rank) % MOD


        return rank

class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer

    def solve(self, A, B):

        A.sort()

        left = 0
        right = 1

        count = 0
        n = len(A)

        while left < n and right < n:

            # Both pointers must point to different indices
            if left == right:
                right += 1
                continue

            diff = A[right] - A[left]

            if diff == B:

                count += 1

                left += 1
                right += 1

                # Skip duplicate values
                while left < n and A[left] == A[left - 1]:
                    left += 1

                while right < n and A[right] == A[right - 1]:
                    right += 1

            elif diff < B:

                right += 1

            else:

                left += 1

        return count
class Solution:
    # @param A : string
    # @return an integer
    def titleToNumber(self, A):
        num = 0
        digit = 0

        for chr in A[::-1]:
            char_num = ord(chr) - ord("A") + 1
            num += (26 ** digit) * char_num
            digit += 1

        return num

        class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return a list of integers
    def solve(self, A, B):
        left = 0
        right = 0
        sum = 0

        while left < len(A) and right < len(A):

            if A[right] == B:
                return[A[right]]

            if sum == B:
                return A[left:right]

            elif sum < B:
                sum += A[right]
                right += 1

            elif sum > B:
                sum -= A[left]
                left += 1

        return [-1]

class Solution:
	# @param A : tuple of integers
	# @param B : tuple of integers
	# @param C : tuple of integers
	# @return an integer
	def minimize(self, A, B, C):

        minimize = float("inf")

        i = 0
        j = 0
        k = 0

        while i < len(A) and j < len(B) and k < len(C):

            diff_A_C = abs(C[k] - A[i])
            diff_B_C = abs(B[j] - C[k])
            diff_A_B = abs(A[i] - B[j])

            max_A_B_C = max(diff_A_B, diff_B_C, diff_A_C)

            minimize = min(minimize, max_A_B_C)

            min_All = min(A[i], B[j], C[k])

            if min_All == A[i]:
                i +=1
            elif min_All == B[j]:
                j +=1
            elif min_All == C[k]:
                k +=1

        return minimize

class Solution:
	# @param A : list of integers
	# @param B : integer
	# @return a list of integers
	def maxone(self, A, B):

        left = 0
        zero_count = 0

        best_length = 0
        best_start = 0

        for right in range(len(A)):
            if A[right] == 0:
                zero_count += 1


            while zero_count > B:
                if A[left] == 0:
                    zero_count -= 1

                left +=1

            current_length = right - left + 1

            if current_length > best_length:
                best_length = current_length
                best_start = left

        return list(range(best_start, best_start + best_length))
