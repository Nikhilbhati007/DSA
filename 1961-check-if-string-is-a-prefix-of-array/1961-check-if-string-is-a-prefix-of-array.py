class Solution(object):
    def isPrefixString(self, s, words):
        st = ""

        for word in words:
            st += word

            if st == s:
                return True

            if len(st) > len(s):
                return False

        return False