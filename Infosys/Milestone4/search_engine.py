import json
import re

# load inverted index
with open("inverted_index.json") as f:
    inverted_index = json.load(f)

# load idf
with open("idf.json") as f:
    idf = json.load(f)
print(inverted_index)


def process_query(query):

    query = query.lower()

    query = re.sub(r"[^\w\s]", "", query)

    tokens = query.split()

    return tokens

# Step 3: Search inverted index
def search(tokens):

    scores = {}

    for word in tokens:

        if word in inverted_index:

            for doc, tf in inverted_index[word]:

                score = tf * idf.get(word, 0)

                if doc not in scores:
                    scores[doc] = 0

                scores[doc] += score

    return scores


def rank_results(scores):
    
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return ranked[:10]


def search_query(query):
    
    tokens = process_query(query)

    scores = search(tokens)

    results = rank_results(scores)

    return results


if __name__ == "__main__":
    
    query = input("Enter search query: ")

    results = search_query(query)

    print("\nTop Results:")

    for doc, score in results:
        print(doc, score)