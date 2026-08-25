import random
import time

def start_timer(target_time):
  start = time.perf_counter()
  enter2 = input(f"Press Enter again after {target_time}  seconds...")
  if enter2 == "":
    end = time.perf_counter()
    run_time = end - start
    print("Elapsed time:", round(run_time, 3))

    if run_time > target_time:
      print(f"({run_time - target_time} seconds too slow)")
    elif run_time == target_time:
      print("u re goat")
    else:
      print(f"({target_time - run_time} seconds too fast)")

def waiting_game():
  target_time = random.randint(2,4)
  print(f"Your target time is {target_time} seconds")
  enter = input("---Press Enter to Begin---")
  if enter == "":
    print("you pressed enter")
    start_timer(target_time)
  else:
    print("you typed some text before pressing enter")
    waiting_game()

waiting_game()