import time

def do_sleep():
    time.sleep(2)

def do_compute():
    sum(i**2 for i in range(5_000_000))

if __name__ == "__main__":
    do_sleep()
    do_compute()