
import asyncio
from .utils import fib
class Worker:
    def __init__(self,inbox,outbox,io_delay,cpu_size): self.inbox=inbox; self.outbox=outbox; self.io_delay=io_delay; self.cpu_size=cpu_size
    async def run(self):
        loop=asyncio.get_running_loop()
        while True:
            msg=await self.inbox.get()
            if msg is None: self.inbox.task_done(); break
            await asyncio.sleep(self.io_delay)
            res = await loop.run_in_executor(None, fib, self.cpu_size)
            await self.outbox.put((msg,res))
            self.inbox.task_done()
async def run_actor(n:int, workers:int, io_delay:float, cpu_size:int):
    inbox=asyncio.Queue(); outbox=asyncio.Queue()
    ws=[Worker(inbox,outbox,io_delay,cpu_size) for _ in range(workers)]
    tasks=[asyncio.create_task(w.run()) for w in ws]
    for i in range(n): await inbox.put(i)
    for _ in ws: await inbox.put(None)
    await inbox.join()
    for t in tasks: await t
    res=[]
    while not outbox.empty(): res.append(await outbox.get())
    return res
