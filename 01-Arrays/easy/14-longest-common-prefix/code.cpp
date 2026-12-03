#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        bool valid = true;
        string result = "";

        for (int i = 0; i < strs[0].size(); i++) {
            char c = strs[0][i];

            for (const string& word: strs) {
                if (i < word.size() && word[i] == c) {
                    continue;
                }
                else {
                    valid = false;
                    break;
                }
            }
            if (valid == false) {
                break;
            }
            result = result + c;
        }
        return result;
    }
};