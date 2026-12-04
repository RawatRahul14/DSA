# LeetCode 33 - Search in Rotated Sorted Array

**Difficulty:** Medium  
**Topics:** Binary Search, Arrays  
**Time Complexity:** O(log n)  
**Space Complexity:** O(1)

## Problem Understanding

We are given an ascending sorted array that has been rotated at an unknown pivot.

We need to find the index of a given target.

- Return the index if the target exists.
- Return `-1` if the target doesn't exist.
- The solution must run in O(log n) time.

**Example:**

```python
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

Output: 4
```

## Core Intuition

Ordinary binary search works because the entire array is sorted.

In a rotated sorted array, the entire array is no longer sorted, but **at least one half of the array is always sorted**.

We can exploit this property.

At every iteration:

- Calculate the middle index.
- Check whether the middle element is the target.
- Identify which half is sorted.
- Check whether the target lies within the sorted half.
- Keep the relevant half and discard the other.

This allows us to retain binary search's O(log n) time complexity.

## Algorithm

### Initialize pointers

```python
left = 0
right = len(nums) - 1
```

### Calculate the middle index

```python
mid = (left + right) // 2
```

If `nums[mid] == target`, return `mid`.

### Check whether the left half is sorted

```python
if nums[left] <= nums[mid]:
```

If this condition is true, the left half is sorted.

Now check whether the target belongs to this range:

```python
if nums[left] <= target <= nums[mid]:
    right = mid - 1
else:
    left = mid + 1
```

If the target lies within the sorted range, search the left half. Otherwise, search the right half.

### Handle the right sorted half

If the left half isn't sorted, the right half must be sorted.

```python
else:
    if nums[mid] <= target <= nums[right]:
        left = mid + 1
    else:
        right = mid - 1
```

### Target not found

If the search space becomes empty:

```python
return -1
```

## Dry Run

Consider:

```python
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
```

| Iteration | Left | Mid | Right | Decision |
|---|---:|---:|---:|---|
| First | 0 | 3 | 6 | Left half sorted; target outside range. Move left. |
| Second | 4 | 5 | 6 | Left half sorted; target outside range. Move right. |
| Third | 4 | 4 | 4 | Target found at index 4. |

The search space is reduced in every iteration until the target is found.

## Complexity Analysis

**Time Complexity: O(log n)**

Each iteration eliminates approximately half of the remaining search space.

The number of iterations grows logarithmically with the input size.

**Space Complexity: O(1)**

We only use a fixed number of variables (`left`, `right`, `mid`). No additional data structures are required.