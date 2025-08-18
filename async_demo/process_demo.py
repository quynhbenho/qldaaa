
from concurrent.futures import ProcessPoolExecutor, as_completed
from .utils import fib
def cpu_task(idx:int, size:int): return fib(size)
def run_cpu(n:int, size:int, workers:int=4):
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return [f.result() for f in as_completed([ex.submit(cpu_task,i,size) for i in range(n)])]
