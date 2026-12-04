# LeetCode 15 - 3Sum

**Difficulty:** Medium  
**Topics:** Arrays, Sorting, Two Pointers  
**Time Complexity:** O(n²)  
**Auxiliary Space Complexity:** O(1), excluding sorting and output

## 1. Problem Understanding

Given an integer array `nums`, find all unique triplets `[a, b, c]` such that:

\[
a+b+c=0
\]

The solution must not contain duplicate triplets.

## 2. Approach: Sorting + Two Pointers

Instead of checking every possible combination of three elements (which takes O(n³)), we can optimize the problem using sorting and the two-pointer technique.

### Step 1: Sort the Array

Sort the array in ascending order.

Sorting allows us to use two pointers efficiently because we know how the sum changes when either pointer moves.

### Step 2: Fix One Element

Iterate through the array using an outer loop.

For every index `i`:

- Treat `nums[i]` as the first element of the triplet.
- Initialize `start = i + 1`.
- Initialize `end = len(nums) - 1`.

Now the problem becomes finding two elements whose sum equals `-nums[i]`.

### Step 3: Apply Two Pointers

While `start < end`, calculate:

\[
sum = nums[i]+nums[start]+nums[end]
\]

There are three possibilities:

**Case 1: Sum equals zero**

- A valid triplet is found.
- Add it to the result.
- Move both pointers inward.
- Skip duplicate values to avoid generating duplicate triplets.

**Case 2: Sum is greater than zero**

- The sum is too large.
- Decrease `end` to select a smaller value.

**Case 3: Sum is less than zero**

- The sum is too small.
- Increase `start` to select a larger value.

### Step 4: Handle Duplicates

Since the array is sorted, duplicate handling becomes straightforward.

**Duplicate fixed elements:**

Skip the current element if it is equal to the previous element.

**Duplicate left and right elements:**

After finding a valid triplet and moving both pointers, skip consecutive elements with the same values.

This ensures every unique triplet is included only once.

## 3. Complexity Analysis

| Operation | Complexity |
|---|---|
| Sorting | O(n log n) |
| Outer iteration | O(n) |
| Two-pointer traversal | O(n) per iteration |
| Overall time | O(n²) |
| Auxiliary space | O(1), excluding sorting |

The output array requires additional space depending on the number of valid triplets.

## 4. Important Edge Cases

1. Array contains fewer than three elements.
2. All elements are zero: `[0, 0, 0, 0]`.
3. Array contains duplicate negative and positive values.
4. No valid triplet exists.
5. Multiple unique triplets exist.
6. Array contains both positive and negative numbers.