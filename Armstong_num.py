# Armstrong num of based on count of digits in the number
def checkArmstrong_num(num):
    flag = False
    count = len(str(num))
    checksum = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        checksum += digit ** count
        temp = temp // 10

    if checksum == num:
        flag = True

    if flag:
        print("Num is Armstrong_num")
    else:
        print("Num is not Armstrong_num")