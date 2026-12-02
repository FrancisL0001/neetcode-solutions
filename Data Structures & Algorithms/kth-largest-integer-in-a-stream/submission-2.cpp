class KthLargest {
private:
    int limit;
    priority_queue<int, vector<int>, greater<int>> heap;
public:
    KthLargest(int k, vector<int>& nums) {
        limit = k;
        for (int num : nums){
            heap.push(num);
            if (heap.size() > limit){
                heap.pop();
            }
        }
    }
    
    int add(int val) {
        heap.push(val);
        if (heap.size() > limit){
            heap.pop();
        }
        return heap.top();
    }
};
