
import argparse, asyncio
from time import perf_counter
from . import sync_demo, thread_demo, asyncio_demo, process_demo, actor_demo
def bench(fn,*a,**k): t0=perf_counter(); r=fn(*a,**k); t1=perf_counter(); return r,t1-t0
def bench_async(coro): t0=perf_counter(); r=asyncio.run(coro); t1=perf_counter(); return r,t1-t0
def cmd_io(args):
    _, ts = bench(sync_demo.run_io, args.n, args.delay); print(f"Baseline sync: {ts:.3f}s")
    if args.mode=='threads':
        _, tt = bench(thread_demo.run_io, args.n, args.delay, args.workers); print(f"Threads:  {tt:.3f}s  (x{ts/tt:.2f})")
    elif args.mode=='asyncio':
        _, ta = bench_async(asyncio_demo.run_io(args.n, args.delay, args.workers)); print(f"asyncio:  {ta:.3f}s  (x{ts/ta:.2f})")
def cmd_cpu(args):
    _, ts = bench(sync_demo.run_cpu, args.n, args.size); print(f"Baseline sync: {ts:.3f}s")
    if args.mode=='threads':
        _, tt = bench(thread_demo.run_cpu, args.n, args.size, args.workers); print(f"Threads:   {tt:.3f}s (GIL-bound)")
    elif args.mode=='processes':
        _, tp = bench(process_demo.run_cpu, args.n, args.size, args.workers); print(f"Processes: {tp:.3f}s (x{ts/tp:.2f})")
def cmd_actor(args):
    _, t = bench_async(actor_demo.run_actor(args.n, args.workers, args.io_delay, args.cpu_size))
    print(f"Actor model: {t:.3f}s")
def main():
    p=argparse.ArgumentParser(description="Async techniques demo")
    s=p.add_subparsers(dest='cmd', required=True)
    p1=s.add_parser("io"); p1.add_argument("--n",type=int,default=20); p1.add_argument("--delay",type=float,default=0.2)
    p1.add_argument("--mode",choices=["threads","asyncio"],default="threads"); p1.add_argument("--workers",type=int,default=8); p1.set_defaults(func=cmd_io)
    p2=s.add_parser("cpu"); p2.add_argument("--n",type=int,default=20); p2.add_argument("--size",type=int,default=28)
    p2.add_argument("--mode",choices=["threads","processes"],default="processes"); p2.add_argument("--workers",type=int,default=8); p2.set_defaults(func=cmd_cpu)
    p3=s.add_parser("actor"); p3.add_argument("--n",type=int,default=50); p3.add_argument("--io-delay",type=float,default=0.05)
    p3.add_argument("--cpu-size",type=int,default=24); p3.add_argument("--workers",type=int,default=6); p3.set_defaults(func=cmd_actor)
    args=p.parse_args(); args.func(args)
if __name__=="__main__": main()
