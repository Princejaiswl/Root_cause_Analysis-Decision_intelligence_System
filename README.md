# AI-Powered Decision Intelligence Platform for Incident Management

## 📌 Overview
Modern enterprise systems generate thousands of alerts, logs, and operational events every day.

This platform combines:

- Event Streaming
- Machine Learning
- Root Cause Analysis
- Decision Intelligence
- Recommendation Generation

to automate incident investigation and support operational decision-making.

The objective is to reduce Mean Time To Resolution (MTTR) and improve system reliability.
---

## 🏗️ Architecture

![Architecture](docs/architecture.png)

---
## Current Capabilities

- Real-time event generation
- Kafka-based event streaming
- Failure prediction using machine learning
- Root cause analysis engine
- Decision recommendation engine
- FastAPI APIs
- Docker deployment

## ⚙️ Tech Stack

- Python
- FastAPI (API layer)
- Apache Kafka (streaming)
- Redis (fast storage)
- MLflow (model tracking)
- Scikit-learn (ML model)
- Docker (containerization)

---

## 🔄 Workflow

1. Data is sent via FastAPI
2. Producer pushes data to Kafka
3. Consumer reads data
4. ML model predicts failure
5. Results stored in Redis

---


## Roadmap

### Phase 1 – Foundation ✅

* [x] FastAPI Backend
* [x] Kafka Event Streaming
* [x] Producer & Consumer Services
* [x] Machine Learning Prediction Engine
* [x] Dockerized Deployment

### Phase 2 – Decision Intelligence ✅

* [x] Root Cause Analysis Engine
* [x] Decision Recommendation Engine
* [x] Event Simulation Framework

### Phase 3 – Advanced Intelligence 🚧

* [ ] Confidence Scoring
* [ ] Incident Severity Classification
* [ ] Impact Analysis
* [ ] Recommendation Prioritization

### Phase 4 – Enterprise Features 📋

* [ ] Interactive Dashboard
* [ ] Real-time Monitoring
* [ ] Alert Correlation
* [ ] Multi-Service Dependency Analysis

### Phase 5 – AI Augmentation 🤖

* [ ] LLM-Assisted RCA
* [ ] Natural Language Incident Reports
* [ ] AI-Powered Remediation Suggestions
* [ ] Conversational Incident Analysis


## ▶️ How to Run

```bash
docker-compose up --build




api.py
consumer.py
producer.py
train_model.py
predictor.py
docker-compose.yml
=======
# AI-Powered Decision Intelligence Platform for Incident Management

## Overview

Modern enterprise systems generate thousands of alerts, logs, and operational events daily.

Engineers spend significant time identifying root causes and determining corrective actions.

This platform automates incident analysis by combining:

- Event Streaming
- Machine Learning
- Root Cause Analysis (RCA)
- Decision Intelligence
- Recommendation Engine

The objective is to reduce Mean Time To Resolution (MTTR) and improve operational decision-making.

---

## Key Features

✅ Real-time Event Ingestion

✅ Kafka-based Event Streaming

✅ Machine Learning Prediction Engine

✅ Automated Root Cause Analysis

✅ Decision Recommendation Engine

✅ FastAPI-based REST APIs

✅ Dockerized Deployment

✅ MLflow Model Tracking

---

## Architecture

Event Source
    │
    ▼
Kafka Producer
    │
    ▼
Kafka Topic
    │
    ▼
Consumer Service
    │
    ▼
ML Prediction Engine
    │
    ▼
Root Cause Analysis Engine
    │
    ▼
Decision Intelligence Engine
    │
    ▼
FastAPI API Layer
    │
    ▼
Action Recommendations

---

## Technology Stack

- Python
- FastAPI
- Apache Kafka
- Redis
- Docker
- MLflow
- Machine Learning

---

## Project Status

Under Active Development

Current Focus:
- RCA Enhancement
- Decision Scoring
- Confidence Estimation
- Dashboard Development

---

## Future Roadmap

- LLM Assisted RCA
- Kubernetes Deployment
- Multi-Service Correlation
- Predictive Incident Management
- Interactive Dashboard

---

## Author

Prince Jaiswal
