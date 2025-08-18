
import asyncio
async def io_task(idx:int, delay:float):
    await asyncio.sleep(delay); return f"io:{idx}"
async def run_io(n:int, delay:float, workers:int=100):
    sem=asyncio.Semaphore(workers)
    async def wrap(i): async with sem: return await io_task(i,delay)
    return await asyncio.gather(*(wrap(i) for i in range(n)))
