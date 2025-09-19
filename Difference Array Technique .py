#Implementation of Difference Array Technique in Python
def build_difference_array(n):
    return [0] * n

def update_difference_array(diff, l, r, value):
    diff[l] += value
    if r + 1 < len(diff):
        diff[r + 1] -= value

def get_final_array(diff):
    result = [0] * len(diff)
    result[0] = diff[0]
    for i in range(1, len(diff)):
        result[i] = result[i - 1] + diff[i]
    return result
#Example usage
diff = build_difference_array(5)
update_difference_array(diff, 1, 3, 2)
print(get_final_array(diff))  # Output: [0, 2, 2, 2, 0]