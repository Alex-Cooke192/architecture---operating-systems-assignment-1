import matplotlib.pyplot as plt

class DataPlotter():
    def __init__(self):
        pass

    def plot_data(self, y, title, ylabel):
        plt.figure()
        plt.plot(range(1, len(y) + 1), y)
        plt.title(title)
        plt.xlabel("Sample")
        plt.ylabel(ylabel)
        plt.grid(True)
        plt.tight_layout()

    def plot_cumulative_data(self, data, title, ylabel):
        plt.figure()

        for pid in data:
            plt.plot(range(1, len(data[pid])+1),
                    data[pid], label=str(pid))

        plt.title(title)
        plt.xlabel("Simulation")
        plt.ylabel(ylabel)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()

