def calc(reverse:int , digit:int) ->int:
    return reverse*10+digit

def rev(num) -> int:
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse = calc(reverse,digit)
        num = num // 10
    return reverse





def main():
    nums = [987, 234, 478, 296, 333, 567, 763, 24569735443, 23698565346]
    print("Original list:", nums)

    nums1 = []

    for num in nums:          # cleaner than using range(len(nums))
        nums1.append(rev(num))
        print(nums1)
        print("______\n")










main()