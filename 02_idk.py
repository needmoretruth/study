import random
import time

print("this is a typing number game")
print("ready (3s strat)")
num = random.randint(0000, 9999)
time.sleep(1)
print("1")
time.sleep(1)
print("2")
time.sleep(1)
ans = input(f"type this {num}: ")
if ans == str(num):
    print("correct")
else:
    print("wrong")
