
def odd_even(num):
    # if num %2 == 0:
    #     return True
    if num & 1 :
        return False
    else:
        return True
    

def main():
    n = 12
    print(odd_even(n))

main()
print(odd_even(12))
print(odd_even(131))

# 1101
# 0001
# -----
# 0001

# 1100 - 12
# 0001
# -----
# 0000

# 000 = 0
# 001 = 1
# 010 = 2
# 011 = 3
# 100 = 4
# 101 = 5
# 110 = 6
