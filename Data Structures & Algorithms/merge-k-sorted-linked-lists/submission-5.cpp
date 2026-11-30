/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        ListNode dummy;
        
        while (lists.size() > 0){
            ListNode* l = lists.back();
            ListNode* cur = &dummy;

            while (cur && cur->next && l){
                if (cur->next->val < l->val){
                    cur = cur->next;
                } else {
                    ListNode* temp = cur->next;
                    cur->next = l;
                    l = l->next;
                    cur = cur->next;
                    cur->next = temp;
                }
            }

            if (l){
                cur->next = l;
            }

            lists.pop_back();
        }

        return dummy.next;
    }
};
