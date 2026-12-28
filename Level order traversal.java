// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(n), for the queue (not counting the result list)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I need the values grouped level by level, from left to right, so I use a queue (BFS).
// If the tree is empty, I return an empty list.
// I start by adding the root to the queue.
// Before each level, I save the queue size, because that is exactly how many nodes the level has.
// I take out that many nodes one by one and add their values to a list.
// As I go, I add their left and right children to the queue for the next level, skipping the null ones.
// Once a level is done, I add its list to result, and I repeat until the queue is empty.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> result=new ArrayList<>();
        Queue<TreeNode> q=new LinkedList<>();
        if(root==null)return result;
        q.add(root);
        while(!q.isEmpty()){
            int size=q.size();
            List<Integer> list=new ArrayList<>();
            for(int i=0;i<size;i++){
                
                TreeNode p=q.poll();
                list.add(p.val);
                if(p.left!=null)q.add(p.left);
                if(p.right!=null)q.add(p.right);
                
            }
            result.add(list);
            
        }
        return result;

    }
}
