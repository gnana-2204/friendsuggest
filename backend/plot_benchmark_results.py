import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the benchmark results
BACKEND_DIR = Path(__file__).parent
CSV_FILE = BACKEND_DIR / "benchmark_comparison_results_corrected.csv"

if not CSV_FILE.exists():
    raise FileNotFoundError(
        f"Benchmark results not found: {CSV_FILE}"
    )

df = pd.read_csv(CSV_FILE)

required_columns = [
    "dataset_users",
    "algorithm",
    "average_latency_ms",
    "average_users_examined",
    "peak_additional_memory_mb",
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing CSV columns: {missing}")

df = df.sort_values("dataset_users")

# 1. Average recommendation latency
plt.figure(figsize=(9, 5))

for algorithm, group in df.groupby("algorithm"):
    plt.plot(
        group["dataset_users"],
        group["average_latency_ms"],
        marker="o",
        label=algorithm
    )

plt.xlabel("Number of users in dataset")
plt.ylabel("Average latency (ms)")
plt.title("Naive vs Optimized: Recommendation Latency")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(BACKEND_DIR / "benchmark_latency_comparison.png")
plt.close()


# 2. Average users examined
plt.figure(figsize=(9, 5))

for algorithm, group in df.groupby("algorithm"):
    plt.plot(
        group["dataset_users"],
        group["average_users_examined"],
        marker="o",
        label=algorithm
    )

plt.xlabel("Number of users in dataset")
plt.ylabel("Average users examined")
plt.title("Naive vs Optimized: Users Examined")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(BACKEND_DIR / "benchmark_users_examined.png")
plt.close()


# 3. Additional memory used
plt.figure(figsize=(9, 5))

for algorithm, group in df.groupby("algorithm"):
    plt.plot(
        group["dataset_users"],
        group["peak_additional_memory_mb"],
        marker="o",
        label=algorithm
    )

plt.xlabel("Number of users in dataset")
plt.ylabel("Peak additional memory (MB)")
plt.title("Naive vs Optimized: Additional Memory")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(BACKEND_DIR / "benchmark_memory_comparison.png")
plt.close()

print("All benchmark graphs generated successfully.")
print("Saved inside the backend folder.")