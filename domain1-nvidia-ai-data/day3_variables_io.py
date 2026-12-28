"""Day 3: Variables, Data Types & Input/Output (NVIDIA Domain 1).

Demonstrates Python primitive data types, explicit type conversion,
arithmetic computation, and formatted f-string output.

Usage:
    py day3_variables_io.py          # Interactive mode
    py day3_variables_io.py --demo   # Non-interactive sample run
"""

from __future__ import annotations

import sys


def compute_training_summary(
    model_name: str,
    epochs: int,
    batch_size: int,
    samples_count: int,
    sec_per_batch: float,
    use_gpu: bool,
) -> dict[str, object]:
    batches_per_epoch = (samples_count + batch_size - 1) // batch_size
    total_batches = batches_per_epoch * epochs
    total_seconds = total_batches * sec_per_batch
    avg_samples_per_sec = (samples_count * epochs) / total_seconds if total_seconds > 0 else 0.0
    return {
        "model_name": model_name,
        "epochs": epochs,
        "batch_size": batch_size,
        "samples_count": samples_count,
        "batches_per_epoch": batches_per_epoch,
        "total_batches": total_batches,
        "estimated_minutes": total_seconds / 60.0,
        "throughput": avg_samples_per_sec,
        "use_gpu": use_gpu,
    }


def display_summary(summary: dict[str, object]) -> None:
    print("\n--- ML Experiment Setup Summary ---")
    print(f"Model Name         : {summary['model_name']} (type={type(summary['model_name']).__name__})")
    print(f"Epochs             : {summary['epochs']} (type={type(summary['epochs']).__name__})")
    print(f"Batch Size         : {summary['batch_size']} (type={type(summary['batch_size']).__name__})")
    print(f"Dataset Samples    : {summary['samples_count']}")
    print(f"GPU Enabled        : {summary['use_gpu']} (type={type(summary['use_gpu']).__name__})")
    print(f"Batches / Epoch    : {summary['batches_per_epoch']}")
    print(f"Total Batches      : {summary['total_batches']}")
    print(f"Estimated Time     : {summary['estimated_minutes']:.2f} min (type={type(summary['estimated_minutes']).__name__})")
    print(f"Throughput         : {summary['throughput']:.1f} samples/sec")


def main() -> None:
    print("=== Day 3: Variables, Data Types & I/O (NVIDIA AI Track) ===")
    if "--demo" in sys.argv:
        print("Mode: Non-interactive demo with sample inputs")
        model_name = "ResNet-18 Baseline"
        epochs = 10
        batch_size = 32
        samples_count = 1200
        sec_per_batch = 0.45
        use_gpu = True
    else:
        model_name = input("Enter model name: ").strip() or "Baseline Model"
        epochs = int(input("Enter number of epochs (int): ").strip())
        batch_size = int(input("Enter batch size (int): ").strip())
        samples_count = int(input("Enter total dataset samples (int): ").strip())
        sec_per_batch = float(input("Enter seconds per batch (float): ").strip())
        use_gpu = input("Use GPU? (y/n): ").strip().lower() == "y"

    summary = compute_training_summary(model_name, epochs, batch_size, samples_count, sec_per_batch, use_gpu)
    display_summary(summary)


if __name__ == "__main__":
    main()
