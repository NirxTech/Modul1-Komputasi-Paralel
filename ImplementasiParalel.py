import multiprocessing
import random
import time
import math

def monte_carlo_chunk(chunk_size):
    """Menghitung titik dalam lingkaran untuk sejumlah sampel"""
    inside = 0
    for _ in range(chunk_size):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            inside += 1
    return inside

def calculate_pi_parallel(num_samples, num_processes):
    """Menghitung π menggunakan multiprocessing"""
    chunk_size = num_samples // num_processes
    
    # Buat pool worker
    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.map(monte_carlo_chunk, [chunk_size] * num_processes)
    
    total_inside = sum(results)
    pi_estimate = 4 * total_inside / (chunk_size * num_processes)
    return pi_estimate

# Testing dengan berbagai jumlah proses
if __name__ == "__main__":
    num_samples = 10_000_000
    
    waktu_serial = 4.2080 

    print(f"{'Proses':<8} | {'Waktu':<10} | {'Speedup':<10} | {'Efficiency':<10}")
    print("-" * 50)

    for num_procs in [1, 2, 4, 8, 16, 32]:
        start_time = time.time()
        pi_est = calculate_pi_parallel(num_samples, num_procs)
        end_time = time.time()
        
        waktu_paralel = end_time - start_time
        
        # Hitung Speedup dan Efficiency
        speedup = waktu_serial / waktu_paralel
        efficiency = speedup / num_procs
        
        print(f"{num_procs:<8} | {waktu_paralel:<10.4f} | {speedup:<10.4f} | {efficiency:<10.4f}")