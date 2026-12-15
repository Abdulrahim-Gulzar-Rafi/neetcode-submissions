class Solution {
public:
    int numUniqueEmails(vector<string>& emails) {
        unordered_set<string> st;
        for (const string s: emails) {
            bool consider = true, is_local = true;
            string local, domain;
            for (const char& c: s) {
                if (c == '@') {
                    is_local = false;
                } else if (c == '+') {
                    consider = false;
                } else {
                    if (is_local && consider && c != '.') {
                        local.push_back(c);
                    } else if (!is_local) {
                        domain.push_back(c);
                    }
                }
            }
            st.insert(local + "@" + domain);
        }
        return st.size();
    }
};