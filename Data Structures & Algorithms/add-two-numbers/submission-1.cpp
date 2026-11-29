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
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode dummy(0);
        ListNode* curr = &dummy;

        int overflow = 0;

        while (l1 && l2){
            int v = l1->val + l2->val + overflow;

            int cur = v%10;
            overflow = v / 10;

            curr->next = new ListNode(cur);
            curr = curr->next;
            
            l1 = l1->next;
            l2 = l2->next;
        }

        while (l1){
            int v = l1->val + overflow;

            int cur = v%10;
            overflow = v / 10;

            curr->next = new ListNode(cur);
            curr = curr->next;
            l1 = l1->next;
        }

        while (l2){
            int v = l2->val + overflow;

            int cur = v%10;
            overflow = v / 10;

            curr->next = new ListNode(cur);
            curr = curr->next;
            l2 = l2->next;
        }

        if (overflow != 0){
            curr->next = new ListNode(overflow);
        }

        return dummy.next;
    }
};
