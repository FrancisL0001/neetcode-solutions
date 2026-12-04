class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> sorted(stones.begin(), stones.end());

        while (sorted.size() > 1){
            int first = sorted.top();
            sorted.pop();
            int second = sorted.top();
            sorted.pop();

            int diff = abs(first - second);

            if (diff > 0){
                sorted.push(diff);
            } 
        }

        return sorted.size() == 1 ? sorted.top() : 0;
    }
};
