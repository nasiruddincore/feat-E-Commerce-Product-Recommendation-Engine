# E-Commerce Product Recommendation Engine:

An industry-grade, end-to-end recommendation system architecture combining graph networks and high-dimensional vector search for real-time item retrieval and predictive ranking.

## 📌 Problem Statement
Modern e-commerce storefronts face high bounce rates and lost revenue opportunities due to information overload. This system addresses this by building a modular, multi-stage personalization pipeline that filters down product catalogs into high-converting, personalized user feeds in milliseconds.

## 🛠️ DSA Concepts & Architectural Framework
* **Hash-Mapped Inverted Indexes:** Enables $O(1)$ profile lookups across complex user interaction history matrices.
* **Graph Adjacency Matrices:** Tracks product co-occurrence weights across shopping sessions.
* **Vector Space Embeddings & ANN Search:** Uses FAISS flat index spaces to compute cosine similarity for near-neighbor product matches.
* **Bounded Priority Queues (Min-Heaps):** Maintains the top $K$ candidate recommendations while enforcing diversity caps in $O(\log K)$ time.

## 🚀 Key Features
* **Multi-Stage Core Pipeline:** Decoupled candidate generation (recall) from predictive ML re-ranking (precision).
* **Industrial Ranker Engine:** Trains a tree-based LightGBM LambdaMART ranking model that directly optimizes position-aware NDCG goals.
* **Bounded Post-Processing:** Enforces category diversity limits using an efficient heap structure to prevent feed saturation.
* **Real-Time Serving Interface:** Provides a lightweight, high-performance FastAPI web server connected to a responsive React demo app dashboard.

## 📂 Project Structure
* `main.py`: Orchestrates mock data synthesis, time-horizon splitting, and model training.
* `app.py`: Sets up the FastAPI endpoint wrapper and handles heap-based diversity logic.
* `src/`: Houses modules for candidate generation networks, text tokenizers, and precision evaluation systems.

## 💻 Running the Infrastructure
```bash
pip install -r requirements.txt
python main.py
uvicorn app:app --reload
