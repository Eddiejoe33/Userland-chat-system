# Userland Chat System 🟢

[![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)](https://www.python.org/) 
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Build](https://img.shields.io/badge/Build-Passing-brightgreen)]()
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)]()
[![Issues](https://img.shields.io/github/issues/Eddiejoe33/Userland-Chat-System)](https://github.com/Eddiejoe33/Userland-Chat-System/issues)

---

## Overview
**Userland Chat System** is a production-ready, real-time chat automation system with database persistence, offline message delivery, and intelligent automated communication.  

It features a web interface, REST API, and advanced automation rules to make chatting smarter.

---

## Features ✅
- Real-time messaging without refreshing
- Automated message sequences
- Keyword-based auto-replies
- Database persistence (SQLite)
- Offline message delivery
- Web interface
- REST API for integrations
- Advanced automation rules

---

## Architecture Diagram

```text
        ┌───────────────┐
        │   Clients     │
        └─────┬─────────┘
              │
              │ WebSocket / TCP
              ▼
        ┌───────────────┐
        │   Server      │
        │  (Python)     │
        └─────┬─────────┘
              │
      ┌───────┴─────────┐
      │   SQLite DB      │
      │   Persistence    │
      └─────────────────┘
