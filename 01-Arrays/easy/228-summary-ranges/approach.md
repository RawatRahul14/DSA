# 228. Summary Ranges

**Difficulty:** Easy  
**Topics:** Arrays, Two Pointers  
**Approach:** Two pointers + Helper Function

## My Approach

I decided to solve this using two pointers, `start` and `end`, to keep track of continuous ranges in the array.

The main idea is to iterate through the array and check whether the current number is consecutive to the previous number.

I used:
- `start` to mark the beginning of the current range.
- `end` to mark the position I'm currently checking. It also acts as the exclusive ending index of the range.

Whenever I find that the current number is not consecutive to the previous one, I know that the previous range has ended.

At that point, I call a helper function to construct the range, append it to the result, and update `start` to the current index.

## How the Helper Function Works

I created a separate function called `str_helper(start, end)` to handle the conversion of a range into a string.

One important detail is that `end` is **exclusive**.

This means the actual range goes from `start` to `end - 1`.

The helper function checks whether the range contains just one element:

- If `start == end - 1`, it means there is only one number, so I append that number directly.
- Otherwise, I construct a range using the first and last numbers, separated by `->`.

This keeps the main loop cleaner and avoids repeating the same string-construction logic.

## Example Walkthrough

**Input:**
```python
nums = [0, 1, 2, 4, 5, 7]
```

| Current comparison | What happens |
|---|---|
| `1 - 0 == 1` | Continue |
| `2 - 1 == 1` | Continue |
| `4 - 2 != 1` | Append `"0->2"` |
| `5 - 4 == 1` | Continue |
| `7 - 5 != 1` | Append `"4->5"` |

After the loop, I call the helper one final time to append the remaining range: `"7"`.

**Output:**
```python
["0->2", "4->5", "7"]
```

## Complexity Analysis

Let `N` be the number of elements in the input array.

**Time Complexity: `O(N)`**

We traverse the array once. Each element is processed a constant number of times, and the helper function performs constant-time work.

**Auxiliary Space Complexity: `O(1)`**

Apart from the output list, we only use a few variables (`start`, `end`) and the helper function. The output itself requires `O(K)` space, where `K` is the number of ranges.