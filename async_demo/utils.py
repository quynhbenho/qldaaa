
from dataclasses import dataclass
from time import perf_counter
def fib(n:int)->int:
    if n<2: return n
    return fib(n-1)+fib(n-2)
@dataclass
class Timer:
    label:str; start:float=0.0
    def __enter__(self): from time import perf_counter as pc; self.start=pc(); return self
    def __exit__(self,*a): from time import perf_counter as pc; self.elapsed=pc()-self.start; print(f"[{self.label}] {self.elapsed:.3f}s")
