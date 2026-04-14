def rev(num):
    reverse = 0
    sign = 1 if num>0 else -1
    
    num = abs(num)
    while num > 0:
        digit = num % 10
        print(digit)
        reverse = reverse * 10 + digit
        num = num // 10
    return reverse* sign
nums = [-1322, 57846744, 3473782, 747925736]
print(rev(nums[0]))
print("always be careful when reversing a number, if the reversed number exceeds the range of 32-bit signed integer, return 0")