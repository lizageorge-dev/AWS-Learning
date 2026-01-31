with open("result.txt", "w") as f:
    for num in range(2, 251):
        primeFlag = True
        # Check divisibility from 2 up to num-1
        for i in range(2, num):
            if num % i == 0:
                primeFlag = False
                break
        if primeFlag:
            f.write(f"{num}\n")
        else:
            print(f"{num} is not prime")

print("Prime numbers are saved in the result file.")