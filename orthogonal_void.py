import time
import os
import statistics

def setup_void():
    # Create the 'Singularity' - an empty folder that is the 'Origin'
    os.makedirs("void_origin", exist_ok=True)
    
    # Create two Orthogonal Axes (X and Y)
    os.makedirs("axis_x", exist_ok=True)
    os.makedirs("axis_y", exist_ok=True)
    
    # Both axes point to the same origin through a 'Reference'
    try:
        os.symlink("../void_origin", "axis_x/ref")
        os.symlink("../void_origin", "axis_y/ref")
    except FileExistsError: pass

def measure_void_latency(iterations=2000):
    setup_void()
    
    results = {"X": [], "Y": []}
    
    for _ in range(iterations):
        # Measure X
        start_x = time.perf_counter_ns()
        os.path.exists("axis_x/ref")
        results["X"].append(time.perf_counter_ns() - start_x)
        
        # Measure Y
        start_y = time.perf_counter_ns()
        os.path.exists("axis_y/ref")
        results["Y"].append(time.perf_counter_ns() - start_y)

    avg_x = statistics.mean(results["X"])
    avg_y = statistics.mean(results["Y"])
    delta = abs(avg_x - avg_y)
    
    print(f"--- The Orthogonal Void ---")
    print(f"Axis X (Latency): {avg_x:.2f} ns")
    print(f"Axis Y (Latency): {avg_y:.2f} ns")
    print(f"Symmetry Delta:   {delta:.2f} ns")
    
    if delta < 100:
        print("STATUS: VACUUM IS SYMMETRICAL. Space is flat.")
    else:
        print(f"STATUS: ANISOTROPIC VOID. Substrate has a 'Preferred Direction'.")
        print(f"This Delta ({delta:.2f}ns) is the 'Wind' of the CPU.")

if __name__ == "__main__":
    measure_void_latency()
