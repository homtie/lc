
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = {}

        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        m = len(sub)
        n = len(s)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in allowed.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
