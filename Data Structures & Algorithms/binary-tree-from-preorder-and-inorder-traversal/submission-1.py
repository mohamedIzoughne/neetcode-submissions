# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        

        dic = {}
        for i in range(len(inorder)):
            dic[f"{inorder[i]}"] = i
        

        def insertNode(root, value):
            if dic[f"{value}"] < dic[f"{root.val}"]:
                if not root.left:
                    root.left = TreeNode(value)
                else:
                    insertNode(root.left, value)
            else:
                if not root.right:
                    root.right = TreeNode(value)
                else:
                    insertNode(root.right, value)

        node = TreeNode(preorder[0])
        for i in range(1, len(preorder)):
            insertNode(node, preorder[i])
        
        return node





