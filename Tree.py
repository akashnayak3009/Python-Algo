# Definition for a  binary tree node
# class TreeNode:
#    def __init__(self, x):
#        self.val = x
#        self.left = None
#        self.right = None
from collections import deque
class Solution:
    # @param A : root node of tree
    # @return a list of list of integers
    def solve(self, A):

        result = []
        

        if A is None:
            return

        queue = deque([A])

        while queue:

            length = []

            s = len(queue)

            for i in range(s):

                node = queue.popleft()

                length.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(length)

        return result

# Definition for a binary tree node
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    # @param A : root node of tree
    # @return a list of integers
    def inorderTraversal(self, A):
        result = []

        def inorder(root,result):
            if root is None:
                return

            inorder(root.left, result)
            result.append(root.val)
            inorder(root.right, result)

        inorder(A , result)

        return result

# Definition for a  binary tree node
# class TreeNode:
#	def __init__(self, x):
#		self.val = x
#		self.left = None
#		self.right = None

class Solution:
	# @param A : root node of tree
	# @return a list of integers
	def preorderTraversal(self, A):
        
        result = []

        def preorder(root,result):

            if root is None:
                return

            result.append(root.val)
            preorder(root.left, result)
            preorder(root.right, result)

        preorder(A, result)
        return result

# Definition for a  binary tree node
# class TreeNode:
#    def __init__(self, x):
#        self.val = x
#        self.left = None
#        self.right = None

class Solution:
    # @param A : root node of tree
    # @return a list of integers
    def solve(self, A):

        result = []

        def rightside(root, level):

            if root is None:
                return


            if level == len(result):
                result.append(root.val)

            rightside(root.right, level + 1)
            rightside(root.left, level + 1)

        rightside(A, 0)

        return result
# Definition for a  binary tree node
# class TreeNode:
#	def __init__(self, x):
#		self.val = x
#		self.left = None
#		self.right = None

class Solution:
	# @param A : root node of tree
	# @return a list of integers
	def postorderTraversal(self, A):

        result = []

        def postorder(root, result):

            if root is None:
                return 

            postorder(root.left, result)
            postorder(root.right, result)
            result.append(root.val)

        postorder(A, result)
        return result
# Definition for a  binary tree node
# class TreeNode:
#    def __init__(self, x):
#        self.val = x
#        self.left = None
#        self.right = None
from collections import deque
class Solution:
    # @param A : root node of tree
    # @return an integer
    def solve(self, A):

        if A is None:
            return 0

        queue = deque([A])
        result = []

        while queue:

            s = len(queue)
            length =[]

            for i in range(s):

                node = queue.popleft()

                length.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            s1 = sum(length)
            result.append(s1)


        if sum(result) == 2 * result[0]:
            return 1

        return 0

        

# Definition for a binary tree node
class TreeNode:
   def __init__(self, x):
       self.val = x
       self.left = None
       self.right = None

from collections import deque

class Solution:
    # @param A : root node of tree
    # @return a list of integers
    def solve(self, A):
        result = []

        if A is None:
            return result

        queue = deque([A])

        while queue:
            node = queue.popleft()

            result.append(node.val)

            if node.left:
                queue.append(node.left)
            elif node.val != -1:
                queue.append(TreeNode(-1))

            if node.right:
                queue.append(node.right)
            elif node.val != -1:
                queue.append(TreeNode(-1))

        return result


from collections import deque
import sys

sys.setrecursionlimit(1000000)

class Solution:
    def solve(self, A):

        if A[0] == -1:
            return None

        root = TreeNode(A[0])
        queue = deque([root])

        i = 1

        while queue:

            parent = queue.popleft()

            # Left child
            if i < len(A):
                if A[i] != -1:
                    left = TreeNode(A[i])
                    parent.left = left
                    queue.append(left)

            i += 1

            # Right child
            if i < len(A):
                if A[i] != -1:
                    right = TreeNode(A[i])
                    parent.right = right
                    queue.append(right)

            i += 1

        return root
