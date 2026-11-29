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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* cur = head;

        int sz = 0;

        while (cur){
            cur = cur->next;
            sz++;
        }

        ListNode dummy = ListNode(0);
        dummy.next = head;
        ListNode* prev = &dummy;
        cur = dummy.next;

        int idx = 0;

        while (cur){
            if (idx == sz - n){
                prev->next = cur->next;
                break;
            }
            cur = cur->next;
            prev = prev->next;
            idx++;
        }

        return dummy.next;
    }
};
