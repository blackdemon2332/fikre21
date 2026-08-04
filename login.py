import time
from datetime import datetime

users = {
    "fikre": "blabla123",
    "mom": "mom2323"
}

failed = 0
locked_time = None

while True:
    if locked_time is not None:
        now = datetime.now()
        passed = (now - locked_time).total_seconds()
        
        if passed < 60:
            print("Account locked. Please wait", int(60 - passed), "seconds.")
            time.sleep(1)
            continue
        else:
            locked_time = None
            failed = 0
            print("Account unlocked. You can try again.")

    u = input("Enter username: ")
    p = input("Enter password: ")

    if u in users and users[u] == p:
        print("Login Successfull")
        break
    else:
        failed = failed + 1
        print("Wrong username or password.")
        print("Failed attempts:", failed)
        
        if failed >= 5:
            locked_time = datetime.now()
            print("Too many wrong tries! Account locked at:", locked_time.strftime("%H:%M:%S"))