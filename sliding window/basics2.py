# B. Variable-size Sliding Window
# The window size changes depending on a condition.

# Example: Find the minimum-length subarray whose sum is at least 7 (positive numbers).

arr = [2, 3, 1, 2, 4, 3]  # Input array of positive integers
target = 7  # Minimum sum we want the subarray to reach or exceed

left = 0  # Left pointer marking the start of the current window
window_sum = 0  # Running sum of elements currently inside the window
min_length = float('inf')  # Track the smallest valid length found so far (start at infinity)

for right in range(len(arr)):  # Expand the window by moving the right pointer across the array
    window_sum += arr[right]  # Add the newly included right element to the window sum

    while window_sum >= target:  # Shrink from the left as long as the window sum meets/exceeds target
        min_length = min(min_length, right - left + 1)  # Update minimum length if current window is shorter
        window_sum -= arr[left]  # Subtract the leftmost element as we remove it from the window
        left += 1  # Move the left pointer one step right to shrink the window

print(min_length)  # Output the length of the smallest valid subarray (2 for [4, 3])