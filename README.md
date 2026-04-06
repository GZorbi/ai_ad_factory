# 🚀 AI Ad Factory

An AI-powered application that generates full marketing creatives — including ad copy and images — from a simple input.

## ✨ Features

- Generate ad copy using LLMs
- Generate marketing images using AI
- Combine text + image into a complete ad
- Simple frontend interface
- FastAPI backend

## 🧠 Tech Stack

- Python (FastAPI)
- OpenAI API (LLM + Image Generation)
- HTML / JavaScript (Frontend)

## ⚙️ How It Works

1. User inputs product and target audience
2. Backend generates:
   - Ad copy (LLM)
   - Image (AI image model)
3. Image is saved and served via API
4. Frontend displays result

## ▶️ Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
