import ollama
import requests
from bs4 import BeautifulSoup

def get_webpage_text(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    for tag in soup(["script", "style"]):
        tag.decompose()
    return soup.get_text(separator='\n', strip=True)

def summarize_webpage(url, model):
    text = get_webpage_text(url)
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": "Summarize this webpage in 5 bullet points."},
            {"role": "user", "content": f"Summarize:\n\n{text[:3000]}"}
        ]
    )
    return response["message"]["content"]

# ---- TEST BOTH MODELS ----
url = "https://www.geeksforgeeks.org/courses?source=google&medium=cpc&device=c&keyword=geeksforgeeks&matchtype=b&campaignid=20039445781&adgroup=147845288105&gad_source=1&gad_campaignid=20039445781&gbraid=0AAAAAC9yBkAqiacBIztpHLlCjNmx34Htq&gclid=Cj0KCQjwkMjOBhC5ARIsADIdb3ennaqqKc9UUyByyEOpg92njejq6RTTDhcgzQHST7ymImRlXgCh4m4aAnVvEALw_wcB"

print("=" * 50)
print("🧠 DEEPSEEK R1 1.5b:")
print("=" * 50)
print(summarize_webpage(url, "deepseek-r1:1.5b"))

print("\n" + "=" * 50)
print("🦙 LLAMA 3.2:")
print("=" * 50)
print(summarize_webpage(url, "llama3.2"))
