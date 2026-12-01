
# Worker Configuration

The prototype uses three logical Workers.

| Worker | CPU | RAM |
|---|---:|---:|
| worker1 | 4 vCPU | 8 GB |
| worker2 | 8 vCPU | 16 GB |
| worker3 | 4 vCPU | 8 GB |

## Total Resources

- Total CPU: 16 vCPU
- Total RAM: 32 GB
- Number of Workers: 3

## Microservices Dataset

| Service | Tenant | CPU | RAM |
|---|---|---:|---:|
| auth | A | 2 | 2 GB |
| products | B | 3 | 4 GB |
| payment | A | 2 | 3 GB |
| notification | C | 1 | 2 GB |
| reservation | B | 2 | 3 GB |

## Placement Constraints

A microservice can be assigned to a Worker only if both conditions are satisfied:

- Available CPU >= required CPU.
- Available RAM >= required RAM.

All algorithms must use the same dataset, service order and resource constraints.
