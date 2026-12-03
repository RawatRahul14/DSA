# 14. Longest Common Prefix

**Difficulty:** Easy  
**Topic:** Strings, Nested Loops  
**Approach:** Character-by-character comparison

## My Approach

Instead of comparing strings in pairs, I decided to use the first string as my reference.

The idea is pretty simple:

- Take the first character of the first string.
- Check whether every other string has the same character at that particular index.
- If all strings match, add that character to my result.
- Move to the next index and repeat.

The moment I encounter a mismatch, or a string doesn't have a character at that index, I stop checking because there is no point in going further. The common prefix has already ended.

## Implementation Logic

I used two loops:

1. **Outer loop:** Iterates through every character of the first string.
2. **Inner loop:** Checks that character against the character at the same index in every string.

I also used a boolean variable `valid` to keep track of whether the current character is common across all strings.

One important thing I had to handle was checking the length of each word before accessing its character.

```python
if i < len(word) and char == word[i]:
```

Python evaluates conditions from left to right. So, if the index is out of bounds, the second condition won't execute. This prevents an `IndexError`.

Once the inner loop finishes successfully, I append the character to my result. If any comparison fails, I break out of the loops.


## Complexity Analysis

Let:
- `N` = Number of strings.
- `M` = Length of the first string.

**Time Complexity:** `O(N × M)` in the worst case.

For every character in the first string, we potentially compare it against every other string.

**Auxiliary Space Complexity:** `O(1)` excluding the returned result.