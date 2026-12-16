from rich.console import Console
from rich.table import Table

class TableGenerator():
    def __init__(self):
        pass

    def create_matlab_tables(self):
        self.create_table() # CPU Usage
        self.create_table() # Memory Usage
        self.create_table() # Virtual Memory Usage
        self.create_table() # Thread Count

    def create_table(self, data, metric):
        console = Console()

        table = Table(title=f"{metric} Results")
        simulation_duration = len(data[0])
        simulation_count = len(data)
        table.add_column("Simulation Number")
        for i in range(simulation_duration):
            table.add_column(f"Sample {i}")

        for j in range(simulation_count):
            table.add_row(f"Simulation {j}", str(format(data[j][0], ".3g")), 
                                            str(format(data[j][1], ".3g")), 
                                            str(format(data[j][2], ".3g")), 
                                            str(format(data[j][3], ".3g")), 
                                            str(format(data[j][4], ".3g")), 
                                            str(format(data[j][5], ".3g")),
                                            str(format(data[j][6], ".3g")),
                                            str(format(data[j][7], ".3g")),
                                            str(format(data[j][8], ".3g")),
                                            str(format(data[j][9], ".3g")))

        console.print(table)
        return