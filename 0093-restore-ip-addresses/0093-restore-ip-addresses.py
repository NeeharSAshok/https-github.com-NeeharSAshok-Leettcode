from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        result: List[str] = []
        parts: List[str] = []

        def backtrack(start: int) -> None:
            if len(parts) == 4:
                if start == n:
                    result.append(".".join(parts))
                return

            # Remaining characters must fit in the remaining (4 - len(parts)) octets
            remaining_octets = 4 - len(parts)
            remaining_chars = n - start
            if remaining_chars < remaining_octets or remaining_chars > remaining_octets * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break

                segment = s[start : start + length]

                # Leading zero is only allowed when the segment is single-digit "0"
                if len(segment) > 1 and segment[0] == "0":
                    break

                if int(segment) > 255:
                    break

                parts.append(segment)
                backtrack(start + length)
                parts.pop()

        backtrack(0)
        return result