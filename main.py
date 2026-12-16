from DataCollector import DataCollector
from DataPlotter import DataPlotter
from TableGenerator import TableGenerator
import matplotlib.pyplot as plt
import psutil
import time

def run_simulation(collector):
    # Initialise variables
    memory_usage = []
    cpu_usage = []
    virtual_memory_usage = []
    thread_count = []

    # Each simulation is 10 seconds long
    for j in range(10):
        time.sleep(1)

        if not collector.check_running():
            break

        try:
            memory_value = collector.collect_memory()
            memory_usage.append(memory_value)

            virtual_memory_value = collector.collect_virtual_memory()
            virtual_memory_usage.append(virtual_memory_value)

            cpu_value = collector.collect_cpu_usage()
            cpu_usage.append(cpu_value)

            thread_count_value = collector.collect_thread_count()
            thread_count.append(thread_count_value)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            break

    return cpu_usage, memory_usage, virtual_memory_usage, thread_count

# Calculate averages of a 2-dimensional array
def calculate_averages(data):
    simulation_count = len(data)
    simulation_length = len(data[0])
    averages = []
    for i in range(simulation_count):
        total = 0
        for j in range(simulation_length):
            total += data[i][j]
        average = total/len(data[i])
        averages.append(average)
    return averages

def main():
    cpu_usage = []
    memory_usage = []
    virtual_memory_usage = []
    thread_count = []

    # Process ID
    pid = 89183

    # Create objects
    collector = DataCollector(pid)
    plotter = DataPlotter()
    tableGenerator = TableGenerator()

    # Initialise CPU measurement
    collector.collect_cpu_usage()

    for i in range(10): # Run 10 simulations
        cpu_sim_values, memory_sim_values, virtual_memory_sim_values, thread_count_sim_values = run_simulation(collector)
        # Put data into a big array of all data
        cpu_usage.append(cpu_sim_values)
        memory_usage.append(memory_sim_values)
        virtual_memory_usage.append(virtual_memory_sim_values)
        thread_count.append(thread_count_sim_values)

    # Display unaveraged results in tables
    tableGenerator.produce_table(cpu_usage, "CPU Usage")
    tableGenerator.produce_table(memory_usage, "Memory Usage")
    tableGenerator.produce_table(virtual_memory_usage, "Virtual Memory Usage")
    tableGenerator.produce_table(thread_count, "Thread Count")

    cpu_usage_avg = calculate_averages(cpu_usage)
    memory_usage_avg = calculate_averages(memory_usage)
    virtual_memory_usage_avg = calculate_averages(virtual_memory_usage)
    thread_count_avg = calculate_averages(thread_count)

    memory_usage_avg = [value / 10**6 for value in memory_usage_avg]
    virtual_memory_usage_avg = [value / 10**6 for value in virtual_memory_usage_avg]

    print(f"Memory values = {memory_usage_avg}")
    print(f"Virtual Memory values = {virtual_memory_usage_avg}")
    print(f"CPU values = {cpu_usage_avg}")
    print(f"Thread count values = {thread_count_avg}")

    # Plot line graphs of averages for each second of the simulation
    plotter.plot_data(cpu_usage_avg, "CPU Usage Monitoring", "CPU Usage (%)")
    plotter.plot_data(memory_usage_avg, "Memory Usage Monitoring", "Memory (MB)")
    plotter.plot_data(virtual_memory_usage_avg, "Virtual Memory Monitoring", "Virtual Memory (MB)")
    plotter.plot_data(thread_count_avg, "Thread Count Monitoring", "Threads")

    plt.show()

if __name__ == "__main__":
    main()