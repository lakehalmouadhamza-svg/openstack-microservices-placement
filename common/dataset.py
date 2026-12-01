
from dataclasses import dataclass


@dataclass(frozen=True)
class Microservice:
    name: str
    tenant: str
    cpu: int
    ram: int


@dataclass(frozen=True)
class WorkerSpec:
    name: str
    total_cpu: int
    total_ram: int


# Keep this order identical for all three algorithms.
WORKERS = [
    WorkerSpec("worker1", 4, 8),
    WorkerSpec("worker2", 8, 16),
    WorkerSpec("worker3", 4, 8),
]

# Keep this service order identical for all three algorithms.
MICROSERVICES = [
    Microservice("auth", "A", 2, 2),
    Microservice("products", "B", 3, 4),
    Microservice("payment", "A", 2, 3),
    Microservice("notification", "C", 1, 2),
    Microservice("reservation", "B", 2, 3),
]
