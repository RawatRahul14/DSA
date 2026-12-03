# 167. Two Sum II – Input Array Is Sorted

**Difficulty:** Medium  
**Topics:** Arrays, Two Pointers  
**Approach:** Opposite-direction Two Pointers

## My Approach

Since the given array is already sorted in ascending order, I decided to use two pointers instead of checking every possible pair.

I placed:
- `i` at the beginning of the array.
- `j` at the end of the array.

Then I calculate the sum of the elements at both positions and compare it with the target.

Based on the sum, I move one of the pointers accordingly.

## Pointer Logic

There are three possible scenarios:

**1. If the sum equals the target**

I've found the required pair, so I return their indices.

Since the problem uses 1-based indexing, I return `[i+1, j+1]`.

**2. If the sum is greater than the target**

I need a smaller sum.

Since the array is sorted in ascending order, I move the right pointer backwards:

```python
j -= 1
```

**3. If the sum is smaller than the target**

I need a larger sum, so I move the left pointer forward:

```python
i += 1
```

I repeat this process until I find the pair.

## Example Walkthrough

**Input:**

```python
numbers = [2, 7, 11, 15]
target = 9
```

| Left | Right | Sum | Action |
|---:|---:|---:|---|
| 2 | 15 | 17 | Move right pointer |
| 2 | 11 | 13 | Move right pointer |
| 2 | 7 | 9 | Found the pair |

**Output:**

```python
[1, 2]
```

## Complexity Analysis

**Time Complexity: `O(N)`**

Both pointers move towards each other. Each pointer can move at most `N` times, so the overall traversal is linear.

**Auxiliary Space Complexity: `O(1)`**

I'm only using two pointers and a few temporary operations. No additional data structure is required.