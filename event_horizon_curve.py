import time
import os
import statistics
import math

def setup_black_hole(limit=45):
    # Create a dense gravitational well
    os.makedirs("well", exist_ok=True)
    for i in range(limit):
        # Each link points to the next, creating a 'crushing' path
        try:
            os.symlink(f"link_{i+1}", f"well/link_{i}")
        except FileExistsError:
            pass
    # The 'Singularity' - the last link points to itself
    try:
        os.symlink(f"link_{limit-1}", f"well/link_{limit-1}")
    except FileExistsError:
        pass

def probe_horizon():
    setup_black_hole()
    print(f"{'Depth (n)':<10} | {'Latency (ns)':<15} | {'Delta (Cost of Depth)'}")
    print("-" * 50)
    
    prev_latency = 0
    for n in range(1, 41): # Approaching the 40-link limit
        path = "well/" + "link_0"
        # We simulate depth by forcing the kernel to resolve n steps
        # In this structure, link_0 -> link_1 -> ... -> link_n
        
        latencies = []
        for _ in range(500):
            start = time.perf_counter_ns()
            try:
                os.stat(f"well/link_{n}") # Testing the depth n
                end = time.perf_counter_ns()
                latencies.append(end - start)
            except OSError:
                break
        
        if not latencies:
            print(f"{n:<10} | {'EVENT HORIZON':<15} | Crossing into ELOOP...")
            break
            
        avg = statistics.mean(latencies)
        diff = avg - prev_latency if prev_latency > 0 else 0
        print(f"{n:<10} | {avg:<15.2f} | {diff:.2f}")
        prev_latency = avg

if __name__ == "__main__":
    probe_horizon()
