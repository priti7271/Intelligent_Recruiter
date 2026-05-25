# 🤖 Intelligent Recruiter - AI-Powered Multi-Agent Recruitment Platform

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://intelligentrecruiter-55kirlqr6yczvklpsmyyjs.streamlit.app/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-green.svg)](https://openai.com/)

## 📌 Overview

**Intelligent Recruiter** is an AI-powered multi-agent system that automates the entire recruitment workflow - from job description creation to candidate ranking and interview scheduling.

Built with **Streamlit** and powered by **LangChain** & **OpenAI API**, this platform simulates a team of specialized AI agents working in parallel to screen resumes, extract skills, calculate match scores, and rank candidates - all in under 60 seconds.

### Live Demo
👉 [https://intelligentrecruiter-55kirlqr6yczvklpsmyyjs.streamlit.app/](https://intelligentrecruiter-55kirlqr6yczvklpsmyyjs.streamlit.app/)

---


### Core Agents

| Agent | Role | Tools Used |
|-------|------|------------|
| **Orchestrator Agent** | Routes tasks, manages workflow, handles errors | LangChain, Custom logic |
| **JD Creator Agent** | Generates structured job descriptions from brief input | OpenAI GPT-4 |
| **Sourcing Agent** | Scans candidate database and validates resumes | File system, PyPDF2 |
| **Screening Agent** | Parses resumes, extracts skills, calculates match scores | spaCy, Sentence Transformers |
| **Scheduler Agent** | Auto-coordinates interviews with calendar links | Google Calendar API (planned) |
| **Offer Agent** | Generates offer letters with e-signature support | PDF generation |
| **Analytics Agent** | Ranks candidates, provides explainable match scores | Pandas, NumPy |

---
## 🏗️ Agent Framework Architecture
┌─────────────────────────┐
│ │
│ USER INPUT │
│ (Job Brief) │
│ │
└───────────┬─────────────┘
│
▼
┌─────────────────────────┐
│ │
│ ORCHESTRATOR AGENT │
│ (Controller) │
│ │
└───────────┬─────────────┘
│
┌──────────────┬──────────────┼──────────────┬──────────────┐
│ │ │ │ │
▼ ▼ ▼ ▼ ▼
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
│ JD │ │ SOURCING │ │SCREENING │ │SCHEDULER │ │ OFFER │
│ CREATOR │ │ AGENT │ │ AGENT │ │ AGENT │ │ AGENT │
│ AGENT │ │ │ │ │ │ │ │ │
└─────┬────┘ └─────┬────┘ └─────┬────┘ └─────┬────┘ └─────┬────┘
│ │ │ │ │
└───────────────┼───────────────┼───────────────┼───────────────┘
│ │ │
▼ ▼ ▼
┌─────────────────────────────────────────────────┐
│ │
│ ANALYTICS AGENT │
│ (Ranking & Final Output) │
│ │
└───────────────────┬─────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│ │
│ HR DASHBOARD │
│ (Final Output) │
└─────────────────────────────────────────────────┘
## ⚙️ System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| **OS** | Windows 10, macOS 11, or Linux (Ubuntu 20.04+) | Any modern OS |
| **RAM** | 4GB | 8GB+ |
| **Storage** | 500MB free space | 1GB |
| **Python** | 3.9 or higher | 3.10+ |
| **Internet** | Required for API calls | Broadband connection |

---

## 📦 Dependencies

Create a `requirements.txt` file with:

```txt
streamlit>=1.28.0
langchain>=0.1.0
openai>=1.0.0
pypdf2>=3.0.0
python-docx>=0.8.11
pandas>=2.0.0
plotly>=5.17.0
sentence-transformers>=2.2.0
spacy>=3.7.0
tiktoken>=0.5.0
python-dotenv>=1.0.0
PyPDF2>=3.0.0
pdfplumber>=0.10.0
