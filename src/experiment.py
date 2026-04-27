import time
from sorter import Sorter
from searcher import Searcher

class Experiment:
    def __init__(self):
        self.sorter = Sorter()
        self.searcher = Searcher()

    def measure_sort_time(self, arr, sort_type):
        start = time.perf_counter_ns()
        if sort_type == "basic":
            self.sorter.basic_sort(arr.copy())
        else:
            self.sorter.advanced_sort(arr.copy())
        return time.perf_counter_ns() - start

    def run_all(self):
        for size in [10, 100, 1000]:
            arr = self.sorter.generate_random_array(size)
            t1 = self.measure_sort_time(arr, "basic")
            t2 = self.measure_sort_time(arr, "advanced")
            print(f"Size {size}: Basic {t1}ns, Advanced {t2}ns")