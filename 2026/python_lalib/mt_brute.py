import concurrent.futures
from concurrent.futures import ProcessPoolExecutor
import time

## This function runs the bruteforce while evenly separating the indexes to speed up search
## divide: (end_index - start_index)/thread_count
def bruteforce(data, func, start_index, end_index, thread_count=16, split_type="divide"):
    with ProcessPoolExecutor(max_workers=thread_count) as executor:
        processes = []

        if split_type == "divide":
            step = (end_index-start_index) // thread_count
            for i in range(thread_count-1):
                processes.append(executor.submit(func, data, start_index+i*step,start_index+(i+1)*step))
            processes.append(executor.submit(func, data, start_index+(thread_count-1)*step, end_index))

        if split_type == "grid":
            steps = []
            pass




        # get results
        res = 0
        for p in concurrent.futures.as_completed(processes):
            res += p.result()
        return res


