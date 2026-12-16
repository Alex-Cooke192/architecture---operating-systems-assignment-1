from DataCollector import DataCollector
from DataPlotter import DataPlotter
from TableGenerator import TableGenerator
import matplotlib.pyplot as plt
import psutil
import sys
import time

def run_simulation(collector, failure_counter):
    failure_threshold = 4
    # Initialise variables
    memory_usage = []
    cpu_usage = []
    virtual_memory_usage = []
    thread_count = []
    initial_Failure_counter = failure_counter

    # Each simulation is 10 seconds long
    for j in range(10):
        time.sleep(1)

        if not collector.check_running():
            print(f'Process with id {collector.pid} has stopped running '
                  f'during a simulation, failure counter = {failure_counter}')
            if failure_counter >= failure_threshold:
                print('Failure counter has exceeded maximum value, ' \
                      'exiting simulation and aborting application')
                sys.exit()
            else:
                failure_counter += 1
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

        except (psutil.NoSuchProcess):
            # Error in the process occured after check_running check
            print(f'Process with ID {collector.pid} no longer '
                  f'exists, failure counter = {failure_counter}')
            if failure_counter >= failure_threshold:
                print('Failure counter has exceeded maximum value, '
                      'exiting simulation and aborting application')
                sys.exit()
            failure_counter += 1
            break
        except (psutil.AccessDenied):
            print(f'Process with ID {collector.pid} is not currently '
                  f'accessible, failiure counter = {failure_counter}')
            if failure_counter >= failure_threshold:
                print('Failure counter has exceeded maximum value, ' \
                      'exiting simulation and aborting application')
                sys.exit()
            failure_counter += 1
            break

    return cpu_usage, memory_usage, virtual_memory_usage, thread_count, failure_counter

# Calculate averages of a 2-dimensional array
def calculate_averages(data):
    averages = []

    for j in range(max(map(len, data), default=0)):
        values = []

        for simulation in data:
            if j < len(simulation):
                values.append(simulation[j])

        averages.append(sum(values) / len(values))

    return averages

def main():
    # Process IDs
    process_IDs = [21195, 21206, 21212]
    failure_counter = 0
    simulation_averages_by_pid = {}

    for process in process_IDs:
        try:
            collector = DataCollector(process)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            print(f"Process with ID {process} is "
                  f"not accessible. Exiting application...")
            sys.exit()
        

    for pid in process_IDs:
        simulation_averages_by_pid[pid] = {
            "CPU Usage": [],
            "Memory Usage": [],
            "Virtual Memory Usage": [],
            "Thread Count": [],
            "Total": []
        }

    plotter = DataPlotter()
    tableGenerator = TableGenerator()

    for pid in process_IDs:
        cpu_usage = []
        memory_usage = []
        virtual_memory_usage = []
        thread_count = []

        collector = DataCollector(pid)

        # Initialise CPU measurement
        collector.collect_cpu_usage()

        for i in range(10): # Run 10 simulations
            (cpu_sim_values, 
             memory_sim_values, 
             virtual_memory_sim_values, 
             thread_count_sim_values, 
             failure_counter) = run_simulation(collector, failure_counter=failure_counter)
            # Put data into a big array of all data
            cpu_usage.append(cpu_sim_values)
            memory_usage.append(memory_sim_values)
            virtual_memory_usage.append(virtual_memory_sim_values)
            thread_count.append(thread_count_sim_values)

        # Display unaveraged results in tables
        tableGenerator.create_table(cpu_usage, f"CPU Usage for process {pid} (%)")
        tableGenerator.create_table(memory_usage, f"Memory Usage for process {pid} (B)")
        tableGenerator.create_table(virtual_memory_usage, f"Virtual Memory Usage for process {pid} (B)")
        tableGenerator.create_table(thread_count, f"Thread Count for process {pid}")

        cpu_usage_avg = calculate_averages(cpu_usage)
        memory_usage_avg = calculate_averages(memory_usage)
        virtual_memory_usage_avg = calculate_averages(virtual_memory_usage)
        thread_count_avg = calculate_averages(thread_count)

        # Put into global storage across all PIDs
        simulation_averages_by_pid[pid]["CPU Usage"] = cpu_usage_avg
        simulation_averages_by_pid[pid]["Memory Usage"] = memory_usage_avg
        simulation_averages_by_pid[pid]["Virtual Memory Usage"] = virtual_memory_usage_avg
        simulation_averages_by_pid[pid]["Thread Count"] = thread_count_avg

        # Convert metrics for readability
        memory_usage_avg = [value / 10**6 for value in memory_usage_avg]
        virtual_memory_usage_avg = [value / 10**6 for value in virtual_memory_usage_avg]

        print(f"Memory values for process {pid} = {memory_usage_avg}")
        print(f"Virtual Memory values for process {pid} = {virtual_memory_usage_avg}")
        print(f"CPU values for process {pid} = {cpu_usage_avg}")
        print(f"Thread count values for process {pid} = {thread_count_avg}")

        # Plot line graphs of averages for each second of the simulation
        plotter.plot_data(cpu_usage_avg, 
                          f"CPU Usage Monitoring for process {pid}", 
                          "CPU Usage (%)")
        plotter.plot_data(memory_usage_avg, 
                          f"Memory Usage Monitoring for process {pid}", 
                          "Memory (MB)")
        plotter.plot_data(virtual_memory_usage_avg, 
                          f"Virtual Memory Monitoring for process {pid}", 
                          "Virtual Memory (MB)")
        plotter.plot_data(thread_count_avg, 
                          f"Thread Count Monitoring for process {pid}", 
                          "Threads")

    # Group data by metric
    all_cpu_usage_avgs = {}
    all_memory_usage_avgs = {}
    all_virtual_memory_usage_avgs = {}
    all_thread_counts = {}
    # Format data to calclate cumulative amounts for each metric across all PIDs
    for pid in process_IDs:
        all_cpu_usage_avgs[pid] = simulation_averages_by_pid[pid]["CPU Usage"]
        all_memory_usage_avgs[pid] = simulation_averages_by_pid[pid]["Memory Usage"]
        all_virtual_memory_usage_avgs[pid] = simulation_averages_by_pid[pid]["Virtual Memory Usage"]
        all_thread_counts[pid] = simulation_averages_by_pid[pid]["Thread Count"]

    total_cpu_usage = [0] * 10
    total_memory_usage = [0] * 10
    total_virtual_memory_usage = [0] * 10
    total_thread_count = [0] * 10

    for pid in process_IDs:
        for i in range(10):
            total_cpu_usage[i] += all_cpu_usage_avgs[pid][i]
            total_memory_usage[i] += all_memory_usage_avgs[pid][i]
            total_virtual_memory_usage[i] += all_virtual_memory_usage_avgs[pid][i]
            total_thread_count[i] += all_thread_counts[pid][i]

    all_cpu_usage_avgs["TOTAL"] = total_cpu_usage
    all_memory_usage_avgs["TOTAL"] = total_memory_usage
    all_virtual_memory_usage_avgs["TOTAL"] = total_virtual_memory_usage
    all_thread_counts["TOTAL"] = total_thread_count

    for key in all_memory_usage_avgs:
        all_memory_usage_avgs[key] = [
            value / 10**6 for value in all_memory_usage_avgs[key]
        ]

    for key in all_virtual_memory_usage_avgs:
        all_virtual_memory_usage_avgs[key] = [
            value / 10**6 for value in all_virtual_memory_usage_avgs[key]
        ]

    plotter.plot_cumulative_data(all_cpu_usage_avgs, 
                                 "CPU Usage across all monitored processes (including total)", 
                                 "CPU Usage (%)")
    plotter.plot_cumulative_data(all_memory_usage_avgs, 
                                 "Memory Usage across all monitored processes (including total)", 
                                 "Memory Usage (MB)")
    plotter.plot_cumulative_data(all_virtual_memory_usage_avgs, 
                                 "Virtual Memory Usage across all monitored processes (including total)", 
                                 "Virtual Memory Usage (MB)")
    plotter.plot_cumulative_data(all_thread_counts, 
                                 "Thread counts across all monitored processes (including total)", 
                                 "Thread Count")

    plt.show()

if __name__ == "__main__":
    main()