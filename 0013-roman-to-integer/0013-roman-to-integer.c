int romanToInt(char* s) {
    int val[128] = {['I']=1, ['V']=5, ['X']=10, ['L']=50, ['C']=100, ['D']=500, ['M']=1000};
    int ans = 0;
    for (int i = 0; s[i]; i++) {
        ans += (val[s[i]] < val[s[i + 1]]) ? -val[s[i]] : val[s[i]];
    }
    return ans;
}