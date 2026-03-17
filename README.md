# WebScour – Distributed Web Crawler and Search Engine

## Project Overview
- Mini distributed web crawler and search engine.
- Crawls web pages, extracts content, builds an inverted index, and provides a searchable interface using FastAPI.
- Demonstrates key components of modern search engines:
  - Web crawling
  - Indexing
  - Ranking using TF-IDF
  - API-based search services

---

## System Architecture
- **Distributed Web Crawler** – Crawls websites in parallel using multiple workers.
- **Indexing Engine** – Processes crawled data, performs text preprocessing, and builds an inverted index.
- **Search Engine** – Computes TF-IDF scores and ranks documents.
- **API and User Interface** – FastAPI-based search API with simple UI to test queries.

---

## Features
- Distributed crawling using **RabbitMQ**
- Multi-worker architecture for parallel crawling
- HTML parsing using **BeautifulSoup**
- Text preprocessing and tokenization
- Term Frequency (TF) calculation
- Inverted Index construction
- Inverse Document Frequency (IDF) computation for ranking
- TF-IDF based document ranking
- Search API built with **FastAPI**
- Simple UI to test search queries

---

## Technologies Used
- **Python** – Core programming language
- **RabbitMQ** – Message broker for distributed crawling
- **BeautifulSoup** – HTML parsing and extraction
- **FastAPI** – API development
- **JSON** – Data storage and exchange
- **TF-IDF** – Information retrieval and ranking

---

## Getting Started

### Prerequisites
- Python 3.10+
- RabbitMQ installed and running
- Required Python packages (`pip install -r requirements.txt`)

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd WebScour

Install dependencies:

pip install -r requirements.txt

Start RabbitMQ server (if not already running).

Running the Crawler
python crawler.py
Running the Search API
uvicorn app:app --reload
Usage

Open API in browser: http://127.0.0.1:8000/docs to test search queries.

Use the simple UI to enter queries and see ranked results based on TF-IDF scores.
