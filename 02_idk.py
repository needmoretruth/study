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
start_time = time.time()
ans = input(f"type this {num}: ")
end_time = time.time()
run_time = end_time - start_time
if ans == str(num):
    print("correct")
    print(f"time: {run_time:.5f}s")
else:
    print("wrong")
    print(f"time: {run_time:.5f}s")
