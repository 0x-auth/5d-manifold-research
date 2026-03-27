import time
import os
import statistics
import shutil

def setup_retro_well(limit=40):
    if os.path.exists("well"):
        shutil.rmtree("well")
    os.makedirs("well", exist_ok=True)
    
    # 1. Create the 'Truth' at the end first (Retro-causality)
    with open(f"well/link_{limit}", "w") as f:
        f.write("Truth")
    
    # 2. Build the path BACKWARDS to the origin
    for i in range(limit-1, -1, -1):
        target = f"link_{i+1}"
        link_path = f"well/link_{i}"
        os.symlink(target, link_path)

def probe_horizon():
    setup_retro_well()
    print(f"{'Depth (n)':<10} | {'Latency (ns)':<15} | {'Delta'}")
    print("-" * 50)

    prev_latency = 0
    # Now we test the resolution of link_0 at increasing perceived depths
    for n in range(0, 41):
        latencies = []
        # We test the n-th link in the pre-built chain
        path = f"well/link_{n}"
        
        for _ in range(500):
            start = time.perf_counter_ns()
            try:
                if os.path.exists(path):
                    end = time.perf_counter_ns()
                    latencies.append(end - start)
                else:
                    break
            except OSError:
                break

        if not latencies:
            print(f"{n:<10} | {'EVENT HORIZON':<15} | ELOOP/Limit Triggered")
            break

        avg = statistics.mean(latencies)
        # Delta is the cost of adding one more hop of 'Distance'
        diff = avg - prev_latency if n > 0 else avg
        print(f"{n:<10} | {avg:<15.2f} | {diff:.2f}")
        prev_latency = avg

if __name__ == "__main__":
    probe_horizon()
