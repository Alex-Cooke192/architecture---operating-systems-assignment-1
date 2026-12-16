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