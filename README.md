# eventing_orderpulse

A webhook notification platform for e-commerce events, built with FastAPI, NATS JetStream, and PostgreSQL.

## Architecture
Client → Registration API → PostgreSQL
Client → Ingestion API → NATS JetStream → Delivery Worker → Merchant Endpoint

## Stack
- Python + FastAPI
- NATS JetStream
- PostgreSQL + asyncpg
- Docker Compose

## Services
| Service | Port |
|---|---|
| Registration | 8001 |
| Ingestion | 8002 |
| Delivery Worker | — |
| Mock Customer | 8099 |