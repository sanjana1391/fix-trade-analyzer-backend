# FIX Trade Log Analyzer – Backend
A production-grade FinTech investigation tool that analyzes FIX logs to reconstruct trade lifecycles, detect anomalies, and generate audit-ready reports.
---
## 🔍 Why This Project Matters

Modern trading platforms generate FIX messages across multiple systems such as:
- Order Management Systems (OMS)
- Exchanges
- Clearing systems

Investigating a single trade often requires:
- Searching multiple log files
- Correlating messages manually
- Understanding protocol-level FIX fields

**FIX Trade Analyzer automates this entire process.**

This project demonstrates real-world skills used in:
- Trading system support (L2 / L3)
- FinTech product engineering
- Production incident investigation
- Data-driven system analysis

---

## 🚀 What the Application Does

1. Accepts a ZIP file containing FIX logs  
2. Searches for a Trade ID across all logs  
3. Decodes FIX messages into structured data  
4. Reconstructs the end-to-end trade lifecycle  
5. Identifies missing or anomalous events  
6. Generates a human-readable trade summary  
7. Exports an audit-ready investigation report  

---
## 🧱 Tech Stack

### Backend
- Python
- FastAPI
- Modular service-based architecture
- Hosted on Render

### Frontend
- React (Vite)
- Enterprise-style dashboard UI
- Hosted on Vercel

---
## 📂 High-Level Architecture
```
React Dashboard (Vercel)
        |
        v
FastAPI Backend (Render)
        |
        +-- FIX Decoder
        +-- Trade Search Engine
        +-- Lifecycle Reconstruction
        +-- Summary & Anomaly Detection
        +-- Export Service
```
---

## 📄 Export Capability (Audit-Ready)

Exports a text report containing:
- Time-ordered FIX messages
- Grouped by source log
- Human-readable trade summary

This mirrors real workflows used in:
- Trade investigations
- Compliance reviews
- Client dispute resolution

---

## 🎯 Ideal Use Cases

- Trading Support Engineering
- FinTech Platform Engineering
- Production Incident Analysis
- Client Trade Investigations
- Internal Tooling & Automation
