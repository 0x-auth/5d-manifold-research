import time
import os
import statistics
import shutil
import subprocess

def setup_chain(base="well_cold", limit=40):
    if os.path.exists(base):
        shutil.rmtree(base)
    os.makedirs(base, exist_ok=True)

    with open(f"{base}/link_{limit}", "w") as f:
        f.write("Truth")

    for i in range(limit-1, -1, -1):
        os.symlink(f"link_{i+1}", f"{base}/link_{i}")

def drop_caches():
    """Best-effort cache drop without root — create/delete junk to pollute cache"""
    junk = "/tmp/cache_buster" if os.path.exists("/tmp") else os.path.expanduser("~/cache_buster")
    try:
        # Write ~10MB of junk to thrash page cache
        with open(junk, "wb") as f:
            f.write(os.urandom(10 * 1024 * 1024))
        os.stat(junk)
        os.unlink(junk)
    except Exception:
        pass

def cold_probe():
    setup_chain()
    print("EVENT HORIZON — COLD PROBE (cache busted between each depth)")
    print(f"{'Depth (n)':<10} | {'Cold Latency (ns)':<20} | {'Delta'}")
    print("-" * 55)

    prev = 0
    for n in range(0, 41):
        path = f"well_cold/link_{n}"
        cold_latencies = []

        for _ in range(50):  # fewer reps — each needs cache bust
            drop_caches()
            start = time.perf_counter_ns()
            try:
                os.stat(path)
                end = time.perf_counter_ns()
                cold_latencies.append(end - start)
            except OSError as e:
                print(f"{n:<10} | {'EVENT HORIZON':<20} | {e.strerror}")
                break

        if not cold_latencies:
            break

        avg = statistics.mean(cold_latencies)
        diff = avg - prev if n > 0 else avg
        marker = " ◄ ANOMALY" if abs(diff) > 50000 else ""
        print(f"{n:<10} | {avg:<20.2f} | {diff:+.2f}{marker}")
        prev = avg

    shutil.rmtree("well_cold", ignore_errors=True)
    print("\nDone. True cost of each symlink hop, uncached.")

if __name__ == "__main__":
    cold_probe()

