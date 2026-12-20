# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if(p.val > q.val):
            temp = q
            q = p
            p = temp
    

        curr = root
        while (curr != None): 
            if(p.val <= curr.val and q.val >= curr.val):
                return curr
            elif(p.val <= curr.val and q.val <=curr.val):
                curr = curr.left
            else:
                curr = curr.right


