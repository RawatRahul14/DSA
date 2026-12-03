# 88. Merge Sorted Array

**Difficulty:** Easy  
**Topics:** Arrays, Two Pointers  
**Approach:** Three Pointers (Backward Traversal)

## My Approach

The first thing I noticed was that `nums1` already has extra space at the end to accommodate all the elements from `nums2`.

So instead of trying to merge both arrays from the beginning, I decided to work backwards from the end.

Why?

Because if I start from the beginning, I might overwrite elements in `nums1` that I haven't processed yet.

Working backwards avoids that issue since the largest elements can be placed directly into the empty positions at the end.

## Pointer Logic

I used three pointers:

- `i = m - 1`: Points to the last actual element in `nums1`.
- `j = n - 1`: Points to the last element in `nums2`.
- `k = m + n - 1`: Points to the last available position in `nums1`.

I compare the elements at `nums1[i]` and `nums2[j]`.

- If `nums1[i]` is greater, I place it at `nums1[k]` and move `i` backwards.
- Otherwise, I place `nums2[j]` at `nums1[k]` and move `j` backwards.
- In both cases, `k` moves backwards because we've filled that position.

I continue this process while both arrays still have elements to compare.

## Handling Remaining Elements

Once the main loop finishes, one of the arrays might still have unprocessed elements.

If `nums2` still has elements, I copy them into the remaining positions of `nums1`.

If `nums2` is exhausted first, there's nothing else to do because the remaining elements of `nums1` are already in their correct positions.

## Example Walkthrough

**Input:**

```python
nums1 = [1, 2, 3, 0, 0, 0]
m = 3

nums2 = [2, 5, 6]
n = 3
```

We start comparing from the end:

| Comparison | Element placed |
|---|---:|
| 3 vs 6 | 6 |
| 3 vs 5 | 5 |
| 3 vs 2 | 3 |
| 2 vs 2 | 2 |
| 1 vs 2 | 2 |
| Remaining element | 1 |

**Final array:**

```python
[1, 2, 2, 3, 5, 6]
```

## Complexity Analysis

**Time Complexity: `O(m + n)`**

We traverse both arrays backwards. Each pointer moves only in one direction, so every element is processed at most once.

**Auxiliary Space Complexity: `O(1)`**

No additional array or data structure is created. Everything is done in-place.