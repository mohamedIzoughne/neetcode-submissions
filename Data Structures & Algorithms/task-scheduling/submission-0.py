from collections import defaultdict


class Solution:

    def leastInterval(self, tasks: list[str], n: int) -> int:
        exists_count = defaultdict(int)
        last_time_n = {}
        for task in tasks:
            exists_count[task] += 1
            last_time_n[task] = 0

        count = 0
        for _ in range(len(tasks)):
            # 1. Pick best available task:
            #    - Must have remaining count > 0
            #    - Prefer tasks already off cooldown (last_time_n == 0) with highest remaining count
            #    - Otherwise pick the one with the smallest remaining cooldown
            best_task = None
            for task in exists_count:
                if exists_count[task] == 0:
                    continue
                if best_task is None:
                    best_task = task
                    continue

                best_ready = last_time_n[best_task] == 0
                curr_ready = last_time_n[task] == 0

                if curr_ready and not best_ready:
                    best_task = task
                elif curr_ready and best_ready:
                    if exists_count[task] > exists_count[best_task]:
                        best_task = task
                elif not curr_ready and not best_ready:
                    if last_time_n[task] < last_time_n[best_task]:
                        best_task = task

            # 2. If best_task is still cooling down, advance time (idles) until it is ready
            wait_cycles = last_time_n[best_task]
            if wait_cycles > 0:
                count += wait_cycles
                for key in last_time_n:
                    last_time_n[key] = max(0, last_time_n[key] - wait_cycles)

            # 3. Execute best_task for 1 cycle
            count += 1
            exists_count[best_task] -= 1

            # 4. Tick down all cooldowns by 1 for this executed cycle, then set best_task cooldown to n
            for key in last_time_n:
                last_time_n[key] = max(0, last_time_n[key] - 1)
            if exists_count[best_task] > 0:
                last_time_n[best_task] = n

        return count