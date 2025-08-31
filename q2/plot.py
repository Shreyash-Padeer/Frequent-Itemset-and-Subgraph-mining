import matplotlib.pyplot as plt
import sys

def read_csv(path):
    data = []
    with open(path, 'r') as file:
        for line in file:
            data.append(line.strip().split(','))
    return data

if len(sys.argv) != 3:
    print("Usage: python script.py <path_to_runtime_results_csv> <output_plot_path>")
    sys.exit(1)

csv_file = sys.argv[1]
plot_path = sys.argv[2]

csv_data = read_csv(csv_file)
header = csv_data[0]
rows = csv_data[1:]   # Extract rows

support = []
fsg = []
gspan = []
gaston = []

for row in rows:
    supp_value, algo, time = row
    time = float(time)
    if algo == "fsg":
        support.append(int(supp_value))
        fsg.append(time)
    elif algo == "gspan":
        gspan.append(time)
    elif algo == "gaston":
        gaston.append(time)

# Plot the execution times
plt.figure(figsize=(10, 6))
plt.plot(support, fsg, label='FSG', marker='^')
plt.plot(support, gspan, label='G-Span', marker='o')
plt.plot(support, gaston, label='Gaston', marker='8')

# Add labels and title
plt.xlabel("Support Values")
plt.ylabel("Execution Time (seconds)")
plt.title("Execution Time vs Support Values")
plt.legend()
plt.grid(True)

plt.savefig(plot_path)
print(f"Plot saved to {plot_path}")
