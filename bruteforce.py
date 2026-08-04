import time

secret = "8768"

count = 0
t1 = time.time()

for x in range(10000):
    count = count + 1
    
    # turn loop number into a 4 digit string
    pin = str(x)
    if len(pin) == 1:
        pin = "000" + pin
    elif len(pin) == 2:
        pin = "00" + pin
    elif len(pin) == 3:
        pin = "0" + pin
    elif len(pin) == 0:
        pin = "0000"

    # print every attempt to the screen so you can see it trying
    print("Trying PIN:", pin)

    if pin == secret:
        t2 = time.time()
        print("\nGot it!")
        print("PIN is:", pin)
        print("Attempts:", count)
        print("Time:", t2 - t1, "seconds")
        break