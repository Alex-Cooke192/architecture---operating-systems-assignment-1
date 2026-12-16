import psutil

class DataCollector:
    def __init__(self, pid):
        self.process = psutil.Process(pid)
        self.pid = pid

    def collect_memory(self):
        return self.process.memory_info().rss

    def collect_virtual_memory(self):
        return self.process.memory_info().vms

    def collect_cpu_usage(self):
        return self.process.cpu_percent()

    def collect_thread_count(self):
        return self.process.num_threads()

    def check_running(self):
        return self.process.is_running()




