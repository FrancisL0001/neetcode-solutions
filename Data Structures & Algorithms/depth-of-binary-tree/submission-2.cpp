/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
private:
    int depth;

    void getdepth(TreeNode* root, int curdepth){
        if (!root) return;

        depth = max(depth, curdepth + 1);
        getdepth(root->left, curdepth + 1);
        getdepth(root->right, curdepth + 1);
    }
public:
    int maxDepth(TreeNode* root) {
        depth = 0;
        if (!root) return depth;

        getdepth(root, 0);

        return depth;
    }
};
