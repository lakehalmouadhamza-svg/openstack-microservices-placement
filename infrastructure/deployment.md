
# Docker Deployment

## 1. Overview

Docker is used to launch five containers representing the five microservices.

The containers use the lightweight nginx:alpine image.

## 2. Container Mapping

| Container | Simulated Worker | Host Port |
|---|---|---:|
| tp-auth | worker1 | 8081 |
| tp-products | worker2 | 8082 |
| tp-payment | worker1 | 8083 |
| tp-notification | worker2 | 8084 |
| tp-reservation | worker2 | 8085 |

## 3. Deployment Procedure

1. Execute the First Fit algorithm.
2. Read the generated JSON placement results.
3. Create one Docker container per placed microservice.
4. Attach placement metadata as Docker labels.
5. Publish each container on its assigned local port.
6. Verify container status and HTTP responses.

## 4. Verification

The following command lists running containers:

    docker ps

Each service can be tested using its local URL:

- http://localhost:8081
- http://localhost:8082
- http://localhost:8083
- http://localhost:8084
- http://localhost:8085

All five services returned HTTP status 200 during the initial test.

## 5. Limitation

All containers run on the same local Docker Engine.

The Worker assignment is simulated and recorded using Docker labels. Containers are not distributed across independent Workers.
