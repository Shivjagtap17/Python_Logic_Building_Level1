# Logic --> Happy Number is a number in which you repeatedly calculate the sum of the squares of its digits until you get 1
def checkHappy_num(num):
    flag = False
    seen = set()

    while num != 1 and num not in seen:
        seen.add(num)
        checksum = 0

        while num > 0:
            digit = num % 10
            checksum += digit ** 2
            num = num // 10

        num = checksum

    if num == 1:
        flag = True

    if flag:
        print("Num is Happy_num")
    else:
        print("Num is not Happy_num")


num = int(input("Enter a number: "))
checkHappy_num(num)

  

 


