def palindrome_partitioner(s: str) -> int:
    if len(s) <= 1:
        return 0
    cuts: int = len(s)
    for i in range(len(s)):
        piece: str = s[:i + 1]
        if piece == piece[::-1]:
            if i == len(s) - 1:
                cuts = 0
            else:
                remaining = palindrome_partitioner(s[i + 1:])
                cuts = min(cuts, remaining + 1)
    return cuts


if __name__ == "__main__":
    print(palindrome_partitioner("aab"))
    print(1)
    # Cut: "a|ab" -> "a" and "ab" (but "ab" is not palindrome)
    # Cut: "aa|b" -> "aa" and "b" (both palindromes) - 1 cut
    print()

    print(palindrome_partitioner("aba"))
    print(0)
    # "aba" is already a palindrome - 0 cuts
    print()

    print(palindrome_partitioner("abcba"))
    print(0)
    # "abcba" is already a palindrome - 0 cuts
    print()

    print(palindrome_partitioner("abcd"))
    print(3)
    # "a|b|c|d" -> 3 cuts needed
    print()

    print(palindrome_partitioner("aabaa"))
    print(0)
    # "aabaa" is already a palindrome - 0 cuts needed
    print()

    print(palindrome_partitioner("abac"))
    print(1)
    # "aba|c" -> 1 cut needed ("aba" and "c" are palindromes)
    print()

    print(palindrome_partitioner(""))
    print(0)
