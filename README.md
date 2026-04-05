# 🌐 Webpage Summarizer using Local LLM

Summarizes any webpage using local AI models 
via Ollama — 100% free and offline!

## Models Used
- DeepSeek R1 1.5b
- LLaMA 3.2

## How to Run
1. Install Ollama
2. Pull models:
ollama pull deepseek-r1:1.5b
ollama pull llama3.2

3. Install requirements:
pip install -r requirements.txt

4. Run:
python summarizer.py

## Tech Stack
- Python
- Ollama
- BeautifulSoup4
