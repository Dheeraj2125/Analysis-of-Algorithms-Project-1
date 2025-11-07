"""skyline_runtime_experiment.py

Runtime validation and performance plotting for the Skyline algorithm

This script implements the divide-and-conquer skyline algorithm, generates
random test inputs, measures runtime for increasing sizes, and outputs a
runtime plot.
"""

import random
import time
import matplotlib.pyplot as plt


def merge_skylines(left, right):
	"""Merge two skylines (lists of (x, height) points) into one skyline.

	Each skyline is a list of points (x, h) where the height changes at x.
	The result is a consolidated skyline with no consecutive points having
	the same height.
	"""

	i = j = 0
	h1 = h2 = 0
	result = []

	def add_point(x, h):
		# Add a point only if the height changes
		if not result or result[-1][1] != h:
			result.append((x, h))

	# Compare skyline edges and merge
	while i < len(left) and j < len(right):
		if left[i][0] < right[j][0]:
			x, h1 = left[i]
			i += 1
		elif right[j][0] < left[i][0]:
			x, h2 = right[j]
			j += 1
		else:
			# same x coordinate
			x = left[i][0]
			h1 = left[i][1]
			h2 = right[j][1]
			i += 1
			j += 1

		add_point(x, max(h1, h2))

	# Append remaining points from left and right
	while i < len(left):
		x, h1 = left[i]
		add_point(x, h1)
		i += 1

	while j < len(right):
		x, h2 = right[j]
		add_point(x, h2)
		j += 1

	return result


def skyline(buildings):
	"""Compute skyline for a list of buildings using divide and conquer.

	Each building is a tuple (l, r, h) for left x, right x, and height.
	Returns a list of (x, height) points describing the skyline.
	"""

	if not buildings:
		return []

	if len(buildings) == 1:
		l, r, h = buildings[0]
		return [(l, h), (r, 0)]

	mid = len(buildings) // 2
	left = skyline(buildings[:mid])
	right = skyline(buildings[mid:])
	return merge_skylines(left, right)


def generate_buildings(n, x_max=10000, h_max=1000):
	"""Generate n random buildings.

	Returns a sorted list of (l, r, h) tuples.
	"""

	buildings = []
	for _ in range(n):
		l = random.randint(0, x_max - 10)
		r = random.randint(l + 1, x_max)
		h = random.randint(1, h_max)
		buildings.append((l, r, h))

	return sorted(buildings)


def run_experiment():
	"""Run runtime experiment and plot results."""

	sizes = [100, 300, 600, 1000, 2000, 4000, 8000]
	times = []

	print("----- Skyline Runtime Experiment -----")
	for n in sizes:
		buildings = generate_buildings(n)
		start = time.time()
		_ = skyline(buildings)
		end = time.time()
		duration = end - start
		times.append(duration)
		print(f"Input size: {n:5d} | Time taken: {duration:.6f} seconds")

	# Plot runtime graph
	plt.plot(sizes, times, marker="o")
	plt.title("Skyline Algorithm Runtime (Divide and Conquer)")
	plt.xlabel("Number of Buildings (n)")
	plt.ylabel("Execution Time (seconds)")
	plt.grid(True)
	plt.savefig("skyline_runtime_graph.png")
	plt.show()

	return sizes, times


def run_tests():
	"""Run a few manual test cases and print their skyline outputs."""

	test_cases = [
		[(2, 9, 10), (3, 7, 15), (5, 12, 12)],
		[(1, 3, 5), (2, 4, 8), (6, 8, 6)],
		[(1, 5, 11), (2, 7, 6), (3, 9, 13), (12, 16, 7), (14, 25, 3)],
		[(2, 4, 4), (3, 5, 6), (10, 12, 3)],
	]

	for i, buildings in enumerate(test_cases, start=1):
		print(f"\nTest Case {i}:")
		print("Input Buildings:", buildings)
		print("Skyline Output:", skyline(buildings))


if __name__ == "__main__":
	# First print manual test case outputs for correctness verification
	run_tests()

	# Then run the performance experiment (timings + plot)
	run_experiment()