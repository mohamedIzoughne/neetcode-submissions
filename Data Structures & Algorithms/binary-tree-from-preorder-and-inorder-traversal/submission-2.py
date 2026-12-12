class Solution:

  def buildTree(
      self, preorder: List[int], inorder: List[int]
  ) -> Optional[TreeNode]:
    dic = {}
    for i in range(len(inorder)):
      dic[inorder[i]] = i

    pre_idx = 0

    def build(left, right):
      nonlocal pre_idx
      if left > right:
        return None

      val = preorder[pre_idx]
      pre_idx += 1

      node = TreeNode(val)
      mid = dic[val]

      node.left = build(left, mid - 1)
      node.right = build(mid + 1, right)
      return node

    return build(0, len(inorder) - 1)