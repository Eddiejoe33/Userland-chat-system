# UserLand Real-Time Chat System 🚀

[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub Repo Size](https://img.shields.io/github/repo-size/Eddiejoe33/Userland-Chat-System)]()
[![Contributors](https://img.shields.io/github/contributors/Eddiejoe33/Userland-Chat-System)]()
[![GitHub Stars](https://img.shields.io/github/stars/Eddiejoe33/Userland-Chat-System?style=social)]()

---

## 🔹 Project Overview

A **production-ready real-time chat system** with automation, offline message delivery, and database persistence.  
Supports **multiple clients, bots, and observers** with Python 3.10+.  

Designed for **Linux and Android (UserLAnd)** environments.

---

## 🗂 Features

- Real-time messaging without refresh  
- Automated message communication  
- Offline message delivery (SQLite)  
- User authentication & rate limiting  
- Command system (`/help`, `/list`, `/stats`)  
- Web interface & REST API ready  
- Advanced automation rules (keyword-based auto-replies, scheduled messages)

---

## 💬 Chat System Workflow

```text
+----------------+       +----------------+       +----------------+
|   Client A     | <---> |  Chat Server   | <---> |   Client B     |
+----------------+       +----------------+       +----------------+
        |                        |
        v                        v
  Automated Bots             Observer Mode
