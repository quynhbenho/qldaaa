
import time
from .utils import fib
def io_task(idx:int, delay:float): time.sleep(delay); return f"io:{idx}"
def cpu_task(idx:int, size:int): return fib(size)
def run_io(n:int, delay:float): return [io_task(i,delay) for i in range(n)]
def run_cpu(n:int, size:int): return [cpu_task(i,size) for i in range(n)]
