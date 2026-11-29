import threading
import time

def generate_report(name):
    print("Report started for", name)
    time.sleep(2)
    print("Report finished for", name)

t = threading.Thread(target=generate_report, args=("Computer Science",))
t.start()
print("Main program is still running...")
t.join()
print("Main program continues after the report.")