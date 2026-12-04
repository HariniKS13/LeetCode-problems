# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        i=0
        def build(left,right):
            nonlocal i
            if left>right:
                return None
            root=TreeNode(preorder[i])
            i+=1
            mid=inorder.index(root.val)
            root.left=build(left,mid-1)
            root.right=build(mid+1,right)
            return root
        return build(0,len(inorder)-1)