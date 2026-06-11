# 🚀 System Failure Prediction Pipeline

## 📌 Overview
This project is a real-time system failure prediction pipeline built using distributed architecture.

It simulates production-like data flow using streaming and machine learning to detect failures and identify root causes.

---

## 🏗️ Architecture

Client → FastAPI → Kafka → Consumer → ML Model → Redis

---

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

## ▶️ How to Run

```bash
docker-compose up --build




api.py
consumer.py
producer.py
train_model.py
predictor.py
docker-compose.yml
