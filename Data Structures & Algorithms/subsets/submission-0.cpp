class Solution {
private:
    vector<vector<int>> res;
    vector<int> curset;

    void backtrack(vector<int> cur, int i, int sz){
        res.push_back(cur);
        if (i == sz){
            return;
        }

        for (int j = i; j < sz; j++){
            cur.push_back(curset[j]);
            backtrack(cur, j + 1, sz);
            cur.pop_back();
        }
    }
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        curset = nums;
        res.push_back({});
        for (int i = 0; i < curset.size(); i++){
            vector<int> cur;
            cur.push_back(curset[i]);
            backtrack(cur, i + 1, curset.size());
            cur.pop_back();
        }

        return res;
    }
};
