import json
import time
from pathlib import Path

from common.dataset import WORKERS, MICROSERVICES
from common.metrics import calculate_metrics


def run_first_fit():
    # Create fresh Worker states for each execution.
    workers = [
        {
            "name": worker.name,
            "total_cpu": worker.total_cpu,
            "total_ram": worker.total_ram,
            "used_cpu": 0,
            "used_ram": 0,
        }
        for worker in WORKERS
    ]

    assignments = []
    unplaced = []

    start_time = time.perf_counter()

    # Process services in their predefined order.
    for service in MICROSERVICES:
        assigned_worker = None

        # First Fit: choose the first Worker with enough CPU and RAM.
        for worker in workers:
            remaining_cpu = worker["total_cpu"] - worker["used_cpu"]
            remaining_ram = worker["total_ram"] - worker["used_ram"]

            if (
                remaining_cpu >= service.cpu
                and remaining_ram >= service.ram
            ):
                assigned_worker = worker
                break

        if assigned_worker is not None:
            assigned_worker["used_cpu"] += service.cpu
            assigned_worker["used_ram"] += service.ram

            assignments.append({
                "service": service.name,
                "tenant": service.tenant,
                "worker": assigned_worker["name"],
                "cpu": service.cpu,
                "ram": service.ram,
            })
        else:
            unplaced.append(service.name)

    execution_time_ms = (time.perf_counter() - start_time) * 1000

    metrics = calculate_metrics(assignments, unplaced, workers)
    metrics["execution_time_ms"] = round(execution_time_ms, 4)

    return {
        "algorithm": "First Fit",
        "assignments": assignments,
        "unplaced": unplaced,
        "workers": workers,
        "metrics": metrics,
    }


def main():
    result = run_first_fit()

    print("\n========== FIRST FIT RESULTS ==========")

    print("\nAssignments:")
    for item in result["assignments"]:
        print(
            f'{item["service"]:15} -> {item["worker"]}'
            f' (CPU: {item["cpu"]}, RAM: {item["ram"]} GB)'
        )

    print("\nWorker resources:")
    for worker in result["workers"]:
        remaining_cpu = worker["total_cpu"] - worker["used_cpu"]
        remaining_ram = worker["total_ram"] - worker["used_ram"]

        print(
            f'{worker["name"]}: '
            f'CPU {worker["used_cpu"]}/{worker["total_cpu"]} '
            f'(remaining {remaining_cpu}), '
            f'RAM {worker["used_ram"]}/{worker["total_ram"]} GB '
            f'(remaining {remaining_ram} GB)'
        )

    print("\nMetrics:")
    for key, value in result["metrics"].items():
        print(f"{key}: {value}")

    print("\nUnplaced services:", result["unplaced"] or "None")

    # Save results in the Student 1 results directory.
    output_dir = Path(__file__).parent / "results"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "first_fit_results.json"
    output_file.write_text(
        json.dumps(result, indent=4),
        encoding="utf-8"
    )

    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    main()
