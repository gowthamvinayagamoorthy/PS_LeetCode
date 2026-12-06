# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        from collections import deque
        q=deque([root])
        res=[]
        sd=False
        while q:
            l=[]
            for _ in range(len(q)):
                node=q.popleft()
                l.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                    
                
            if sd:
                res.append(l[::-1])
                sd=False
            else:
                res.append(l)
                sd=True
            
        return (res)
        