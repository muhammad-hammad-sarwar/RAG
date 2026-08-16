from dotenv import load_dotenv
from langchain_qdrant import QdrantVectorStore
from ingestion import embeddings
from google import genai
from google.genai import types
from prompts import generate_fanout_system_prompt, generation_system_prompt
from reciprocal_rank_fusion import reciprocal_rank_fusion
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

input_query = input("> ")
# Query Translation Parallel Query Fanout

qdrant = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    collection_name="oop",
    url="http://localhost:6333",
)

# 1. Generate Queries by LLM

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=input_query,
    config=types.GenerateContentConfig(
        system_instruction=generate_fanout_system_prompt(input_prompt=input_query, doc="oop in c++"),
        response_mime_type="application/json",
        response_schema=list[str]
    ),
)

queries = response.parsed
searchResult = []
print(f"Queries Created: {queries}")

for query in queries:
    docs = qdrant.similarity_search(query, k=5)
    searchResult.append(docs)

rankings = reciprocal_rank_fusion(rankings=searchResult)
# Fanout ------ END

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=input_query,
    config=types.GenerateContentConfig(
        system_instruction=generation_system_prompt(rankings)
    ),
)

print(f"Final Response {response.text}")