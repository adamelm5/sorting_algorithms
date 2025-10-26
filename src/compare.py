import random
import time

## create a random list of distinct integers
def create_random_list(size):
    lst = list(range(size))
    random.shuffle(lst)
    return lst

## measure execution time for sorting algorithms
def measure_sort_time(sort_function, array):
    array_copy = array.copy()
    start_time = time.time()
    sort_function(array_copy)
    end_time = time.time()
    return end_time - start_time

## compare sorting algorithms
def compare_sort_methods(array_size, num_trials, sort_methods):
    method_names = [func.__name__ for func in sort_methods]
    avg_times = [0] * len(sort_methods)
    for i in range(num_trials):
        test_list = create_random_list(array_size)
        print(f"\n--- Trial {i + 1} ---")
        for i, sort_method in enumerate(sort_methods):
            time_taken = measure_sort_time(sort_method, test_list)
            avg_times[i] += time_taken
    
    for i in range(len(avg_times)):
        avg_times[i] /= num_trials
    
    return method_names, avg_times

## draw a graph of the execution times
def draw_sort_methods(method_names, execution_times, file_name):
    import matplotlib.pyplot as plt
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(method_names, execution_times, color=['red', 'blue', 'green', 'orange', 'purple'])
    plt.ylabel('Execution Time (seconds)')
    plt.title('Sorting Algorithm Performance Comparison')
    for bar, time_val in zip(bars, execution_times):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(execution_times)*0.01, 
                f'{time_val:.4f}s', ha='center', va='bottom')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(file_name)
    plt.close()
    print(f"\nGraph saved in  {file_name}")