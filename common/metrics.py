
def calculate_metrics(assignments, unplaced, workers):
    total_cpu = sum(w["total_cpu"] for w in workers)
    total_ram = sum(w["total_ram"] for w in workers)

    allocated_cpu = sum(w["used_cpu"] for w in workers)
    allocated_ram = sum(w["used_ram"] for w in workers)

    used_workers = sum(
        1 for worker in workers
        if worker["used_cpu"] > 0 or worker["used_ram"] > 0
    )

    return {
        "services_placed": len(assignments),
        "services_unplaced": len(unplaced),
        "workers_used": used_workers,
        "cpu_utilization_percent": round(
            allocated_cpu / total_cpu * 100, 2
        ) if total_cpu else 0,
        "ram_utilization_percent": round(
            allocated_ram / total_ram * 100, 2
        ) if total_ram else 0,
        "allocated_cpu": allocated_cpu,
        "allocated_ram": allocated_ram,
        "total_cpu": total_cpu,
        "total_ram": total_ram,
    }
