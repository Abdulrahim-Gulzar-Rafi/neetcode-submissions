class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<int> v = {1};
        vector<vector<int>> answer = {v};
        for (int i = 1; i < numRows; i++) {
            vector<int> temp;
            temp.push_back(1);
            for (int i = 1; i < (int)v.size(); i++) {
                temp.push_back(v[i] + v[i-1]);
            }
            temp.push_back(1);
            v = temp;
            answer.push_back(temp);
        }
        return answer;
    }
};