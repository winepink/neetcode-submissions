# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        if not subRoot:
            return True
        def isSame(head1,head2):
            if not head1 and not head2:
                return True
            elif not head1 or not head2:
                return False
            elif head1.val==head2.val:
                return isSame(head1.left,head2.left) and isSame(head1.right,head2.right)
            else:
                return False
        if root.val == subRoot.val and isSame(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
