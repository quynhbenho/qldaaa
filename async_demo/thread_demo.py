
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from .utils import fib
def io_task(idx:int, delay:float): time.sleep(delay); return f"io:{idx}"
def cpu_task(idx:int, size:int): return fib(size)
def run_io(n:int, delay:float, workers:int=8):
    with ThreadPoolExecutor(max_workers=workers) as ex:
        return [f.result() for f in as_completed([ex.submit(io_task,i,delay) for i in range(n)])]
def run_cpu(n:int, size:int, workers:int=8):
    with ThreadPoolExecutor(max_workers=workers) as ex:
        return [f.result() for f in as_completed([ex.submit(cpu_task,i,size) for i in range(n)])]
