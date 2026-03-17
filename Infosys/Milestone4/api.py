from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# load inverted index
with open("inverted_index.json") as f:
    inverted_index = json.load(f)

# load idf
with open("idf.json") as f:
    idf = json.load(f)


def search(query):
    scores = {}

    words = query.lower().split()

    for word in words:
        if word in inverted_index:
            for doc, tf in inverted_index[word]:
                score = tf * idf.get(word, 0)

                if doc not in scores:
                    scores[doc] = 0

                scores[doc] += score

    results = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return results[:10]


@app.get("/search")
def search_api(q: str):
    results = search(q)
    return {"results": results}