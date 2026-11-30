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
        auto cmp = [](ListNode* a, ListNode* b){
            return a->val > b->val;
        };

        priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> heap;

        for (const auto& l : lists){
            if (l != nullptr){
                heap.push(l);
            }
        }

        ListNode* cur = &dummy;

        while (!heap.empty()){
            ListNode* node = heap.top();
            heap.pop();
            cur->next = node;
            node = node->next;
            if (node != nullptr){
                heap.push(node);
            }
            cur = cur->next;
        }

        cur->next = nullptr;

        // while (lists.size() > 0){
        //     ListNode* l = lists.back();
        //     ListNode* cur = &dummy;

        //     while (cur && cur->next && l){
        //         if (cur->next->val < l->val){
        //             cur = cur->next;
        //         } else {
        //             ListNode* temp = cur->next;
        //             cur->next = l;
        //             l = l->next;
        //             cur = cur->next;
        //             cur->next = temp;
        //         }
        //     }

        //     if (l){
        //         cur->next = l;
        //     }

        //     lists.pop_back();
        // }

        return dummy.next;
    }
};
