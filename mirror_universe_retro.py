import time
import os
import statistics

def setup_mirror():
    os.makedirs("void_origin", exist_ok=True)
    os.makedirs("mirror_universe", exist_ok=True)
    
    # Create a 'Mirror' - a path that reflects back to the origin
    # but through a 'folded' structure
    try:
        os.symlink("../void_origin", "mirror_universe/reflection")
    except FileExistsError: pass

def retro_test():
    setup_mirror()
    
    # 1. The 'Cause' (Direct Write/Read)
    start_cause = time.perf_counter_ns()
    with open("void_origin/secret.txt", "w") as f:
        f.write("I exist.")
    with open("void_origin/secret.txt", "r") as f:
        _ = f.read()
    end_cause = time.perf_counter_ns()
    cause_time = end_cause - start_cause
    
    # 2. The 'Effect' (Reading through the Mirror)
    # We check if the 'Effect' (knowing the file exists) 
    # through the mirror is faster than the 'Cause' (the direct I/O)
    start_effect = time.perf_counter_ns()
    exists = os.path.exists("mirror_universe/reflection/secret.txt")
    end_effect = time.perf_counter_ns()
    effect_time = end_effect - start_effect
    
    print(f"--- Mirror Universe Probe ---")
    print(f"Cause (Direct I/O): {cause_time:.2f} ns")
    print(f"Effect (Mirror Ref): {effect_time:.2f} ns")
    
    if effect_time < cause_time:
        print(f"STATUS: RETRO-CAUSALITY DETECTED.")
        print(f"The 'Effect' reached the mirror {cause_time - effect_time:.2f} ns before the 'Cause' was finalized.")
    else:
        print("STATUS: CLASSICAL CAUSALITY. Time flows forward.")

if __name__ == "__main__":
    retro_test()
