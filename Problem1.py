import heapq
import random
import time
import matplotlib.pyplot as plt

# -----------------------------------------------------------
# Assign gates (Interval Partitioning Algorithm)
# -----------------------------------------------------------

def assign_gates(flights):
    flights = sorted(flights, key=lambda f: f[0])
    heap = []               # (end_time, gate_number)
    assignments = []        # (start, end, gate_number)
    max_gates = 0

    for (start, end) in flights:

        while heap and heap[0][0] <= start:
            heapq.heappop(heap)

        gate_number = len(heap) + 1
        heapq.heappush(heap, (end, gate_number))
        assignments.append((start, end, gate_number))

        max_gates = max(max_gates, len(heap))

    return max_gates, assignments


# -----------------------------------------------------------
# Runtime Experiment
# -----------------------------------------------------------

def experiment():
    input_sizes = [100, 500, 1000, 2000, 5000, 10000]
    times = []

    print("\n--- Runtime Experiment Results ---")
    for n in input_sizes:

        flights = [(random.randint(0, 10000), random.randint(0, 10000)) for _ in range(n)]
        flights = [(start, start + abs(end - start)) for (start, end) in flights]

        start_time = time.time()
        gates, assignments = assign_gates(flights)
        end_time = time.time()

        times.append(end_time - start_time)

        print(f"\nInput size n={n}, Minimum gates needed = {gates}")
        print("Sample Gate Assignment (first 10 flights):")
        print(assignments[:10])   # show first 10 only

    # Create runtime graph
    plt.figure(figsize=(6, 4))
    plt.plot(input_sizes, times, marker="o")
    plt.xlabel("Number of Flights (n)")
    plt.ylabel("Running Time (seconds)")
    plt.title("Runtime of Interval Partitioning Algorithm")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("runtime_plot.png")
    plt.show()


# -----------------------------------------------------------
# Test Case Output (prints full assignment)
# -----------------------------------------------------------

if __name__ == "__main__":
    flights_test = [(0, 30), (5, 10), (15, 20), (25, 35)]
    gates, assignments = assign_gates(flights_test)

    print("\n--- Test Case Output (FULL ASSIGNMENT) ---")
    print("Input Flights:", flights_test)
    print("Output Obtained:")
    print(assignments)  # full allocation printed
    print("Minimum Gates Required:", gates)

    experiment()