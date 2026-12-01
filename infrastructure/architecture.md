
# Project Architecture

## 1. Overview

This project implements a prototype for comparing microservice placement algorithms in a containerized environment.

The prototype uses Python for resource allocation and Docker for launching containers.

## 2. Architecture Components

- Central Controller: coordinates algorithm execution and deployment.
- Common Module: contains the shared Workers and microservices dataset, and metrics.
- First Fit: assigns each microservice to the first Worker with sufficient CPU and RAM.
- Best Fit: selects the most suitable available Worker.
- Round Robin: distributes microservices using a circular Worker order.
- Docker Engine: launches the microservice containers locally.
- Comparison Module: compares the results of the three algorithms.

## 3. Execution Flow

1. Load the shared dataset.
2. Execute a placement algorithm.
3. Calculate resource utilization.
4. Save placement results.
5. Optionally deploy containers using Docker.
6. Compare algorithm performance.

## 4. Important Limitation

The Workers are logical simulated machines, not independent physical or virtual machines.

All Docker containers run on one local Docker Engine.

The prototype demonstrates placement decisions and container deployment, but does not implement a real distributed Cloud infrastructure.
