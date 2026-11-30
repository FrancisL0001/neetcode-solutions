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
    ListNode* reverseKGroup(ListNode* head, int k) {
        int tracker = 0, total = 0;

        ListNode* cur = head;
        ListNode* prev = nullptr;
        ListNode* dummy = new ListNode();
        ListNode* prevend = dummy; 

        int n = 0;
        while (cur){
            n++;
            cur = cur->next;
        }

        cur = head;

        while (cur){
            ListNode* temp = cur->next; 
            ListNode* curhead = cur;
            cur->next = prev;
            prev = cur;
            cur = temp;

            tracker++;
            total++;

            if (tracker == k){
                prevend->next = curhead;
                while (prevend->next != nullptr){
                    prevend = prevend->next;
                }
                prev = nullptr;
                tracker = 0;

                if (n - total < k){
                    prevend->next = cur;
                    break;
                }
            }
        }

        return dummy->next;
    }
};
