import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from compare import compare_sort_methods, draw_sort_methods
from sort_algorithms import *


if __name__ == "__main__":

    print()
    array_size = 1000
    num_trials = 5
    sort_methods = [selection_sort, insertion_sort, bubble_sort, merge_sort, quick_sort]

    method_names, avg_times = compare_sort_methods(array_size, num_trials, sort_methods)
    
    print(f"\nAverage execution times for arrays of size {array_size} over {num_trials} trials:")
    for name, time_val in zip(method_names, avg_times):
        print(f"{name}: {time_val:.6f} seconds")
    
    draw_sort_methods(method_names, avg_times, file_name="graph/sort_methods.png")