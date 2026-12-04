# LeetCode 238 - Product of Array Except Self

**Difficulty:** Medium
**Topics:** Arrays, Prefix Products, Suffix Products
**Time Complexity:** O(n)
**Auxiliary Space Complexity:** O(n)

## 1. Problem Understanding

Given an integer array `nums`, return an array `answer` where:

\[
answer[i] = \prod_{j \neq i} nums[j]
\]

Each output element must contain the product of every element except the one at its corresponding index.

**Constraints:**

- Division is not allowed.
- The solution should run in O(n) time.
- Zeroes must be handled correctly.

## 2. Approach: Prefix and Suffix Products

The key observation is that the product of all elements except the current element can be divided into two independent parts:

\[
answer[i] = LeftProduct[i] \times RightProduct[i]
\]

Where:

- `LeftProduct[i]` = Product of all elements before index `i`.
- `RightProduct[i]` = Product of all elements after index `i`.

### Step 1: Initialize Variables

Maintain two running products:

- `l_mul = 1` for prefix products.
- `r_mul = 1` for suffix products.

Create:

- An empty `left` array.
- A `right` array initialized with ones and having the same length as `nums`.

### Step 2: Calculate Prefix and Suffix Products

Traverse the array from left to right.

During every iteration:

1. Append the current `l_mul` to `left`.
2. Store the current `r_mul` at the corresponding reverse index in `right`.
3. Multiply `l_mul` by the current element from the left.
4. Multiply `r_mul` by the corresponding element from the right.

The prefix and suffix products are calculated simultaneously in a single traversal.

### Example

Input:

```python
nums = [1, 2, 3, 4]
```

Prefix products:

```python
left = [1, 1, 2, 6]
```

Suffix products:

```python
right = [24, 12, 4, 1]
```

### Step 3: Combine Both Arrays

Multiply corresponding elements from `left` and `right`.

\[
answer[i] = left[i] \times right[i]
\]

Result:

```python
[24, 12, 8, 6]
```

## 3. Complexity Analysis


| Operation                   | Complexity |
| ----------------------------- | ------------ |
| Prefix and suffix traversal | O(n)       |
| Combining both arrays       | O(n)       |
| Overall time                | O(n)       |
| Auxiliary space             | O(n)       |

The additional space comes from maintaining separate prefix and suffix arrays.
