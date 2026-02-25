# Inventory Management System – Assessment Submission

## Overview

This project is a minimal, structured Inventory Management system built using:

- Python (Flask)
- SQLAlchemy
- SQLite
- RESTful API design
- Bootstrap frontend

The system supports:

- Product creation
- Stock tracking
- Reservation (PENDING state)
- Confirmation
- Cancellation with stock restoration
- State validation enforcement

---

## Architecture

### Backend
- Flask with Blueprint-based modular routing
- SQLAlchemy ORM
- Separation of:
  - Product model
  - Reservation model
  - Routes
  - Database logic

### Frontend
- Minimal HTML + Bootstrap
- Fetch-based API integration
- State-aware UI rendering

---

## Technical Decisions

### Explicit Reservation States
Reservation can only be:
- PENDING
- CONFIRMED
- CANCELLED

Invalid transitions are prevented.

### Stock Integrity Protection
- Stock deducted only during reservation
- Restored on cancellation
- Cannot confirm/cancel non-PENDING reservations

### Simplicity First
- No unnecessary abstractions
- Clear REST endpoints
- Predictable API contracts

---

## Correctness Guarantees

- Prevent negative stock
- Prevent over-reservation
- Guard invalid state transitions
- Input validation on all endpoints

---

## AI Usage

AI was used for:

- Reviewing architecture
- Improving separation of concerns
- Suggesting UI refinements
- Validating state transition safety

All AI-generated code was manually reviewed and verified before integration.

---

## Risks & Tradeoffs

- No authentication layer
- SQLite not production-ready
- No automated tests (manual verification performed)
- No concurrency handling

---

## Possible Extensions

- Add automated tests (pytest)
- Add authentication/authorization
- Use Postgres instead of SQLite
- Add schema validation (Pydantic / Marshmallow)
- Introduce transaction-level locking

---

## How to Run

Install dependencies:

pip install -r requirements.txt

Run backend:

python run.py

Backend runs on:

http://127.0.0.1:5000

Open frontend:

index.html