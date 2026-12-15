class Solution {
public:
    bool isIsomorphic(string s, string t) {
        vector<int> map(130, -1);
        unordered_set<int> st;
        for (int i = 0; s[i]; i++) {
            int asc = static_cast<int>(s[i]);
            int asc_t = static_cast<int>(t[i]);
            if (map[asc] == -1) {
                if (st.find(asc_t) != st.end()) return false;
                map[asc] = static_cast<int>(asc_t);
                st.insert(asc_t);
            } else {
                if (map[asc] != asc_t) {
                    return false;
                }
            }
        }
        return true;
    }
};