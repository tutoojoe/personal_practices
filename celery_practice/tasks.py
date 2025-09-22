from celery import Celery
from time import sleep

app = Celery('tasks', broker="redis://localhost:6379", backend="redis://localhost:6379")

@app.task
def process_data(x,y):
    i=0
    print("Starting processing...")
    while i<5:
        sleep(1)
        print(f"Processing in  {5-i} seconds")
        i+=1
    return x**2 + y**2