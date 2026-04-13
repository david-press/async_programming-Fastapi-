# 🚀 Async Concurrent API (FastAPI)

## 📌 Overview

This project demonstrates how to use **asynchronous programming in FastAPI** to build a system that fetches data from multiple sources at the same time and combines the results into one response.

---

## 🎯 What This Project Shows

* How `async / await` works in real applications
* How to handle multiple tasks concurrently
* The difference between **sequential** and **concurrent execution**
* How backend systems aggregate data from multiple sources

---

## ⚙️ How It Works

Instead of running tasks one after another:

* Traditional approach → slow (tasks wait for each other)
* Async approach → efficient (tasks run at the same time)

Result: **much faster response time**

---

## 🌐 Two Modes Implemented

### 1. Online Mode (Real APIs)

* Fetches data from external APIs
* Requires internet connection
* Simulates real-world backend behavior

---

### 2. Offline Mode (Mock Data)

* Uses locally simulated data
* No internet required
* Helps test and understand async behavior in a controlled environment

---

## 🔗 API Endpoint

```
GET /api/v1/dashboard/
```

This endpoint returns combined data from multiple sources.

---
## Project structure
Day4 - async prorammings:
├───.history
├───projecta(online_mode)
│   ├───.history
│   │   └───app
│   │       ├───routers
│   │       └───services
│   ├───app
│   │   ├───.history
│   │   ├───routers
│   │   │   └───__pycache__
│   │   ├───services
│   │   │   └───__pycache__
│   │   └───__pycache__
│   └───__pycache__
└───projectb(offline_mode)
    ├───.history
    │   └───app
    │       ├───router
    │       └───services
    ├───app
    │   ├───router
    │   │   └───__pycache__
    │   └───services
    │       └───__pycache__
    └───__pycache__

## ⏱ Performance Insight

* Sequential execution → slow (tasks run one by one)
* Concurrent execution → faster (tasks run together)

Async programming reduces **waiting time**, not computation time.

---

## ⚠️ Challenges Faced & Fixed

* Calling internal APIs via HTTP (caused failures)
* Incorrect route configuration
* Blocking code inside async functions
* Misunderstanding how async actually works

---

## 🧠 Key Takeaways

* Async is about **efficiency**, not raw speed
* The event loop manages task execution
* Concurrency allows better use of waiting time
* Proper architecture matters more than just writing code

---

## 🚀 Conclusion

This project builds a strong foundation in **async programming**, which is essential for modern backend systems like APIs, dashboards, and distributed services.
