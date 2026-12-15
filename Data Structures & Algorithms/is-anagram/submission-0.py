class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        unique_words_s = sorted(set(s))
        unique_words_t = sorted(set(t))
        if (unique_words_s == unique_words_t):
            unique_words_s_count = [s.count(i) for i in unique_words_s]
            unique_words_t_count = [t.count(i) for i in unique_words_t]
            if (unique_words_s_count == unique_words_t_count):
                return True
            else:
                return False
        else:
            return False