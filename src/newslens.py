
import csv
from itertools import combinations
from pathlib import Path
import matplotlib.pyplot as plt
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


def main():
    file_path = Path(__file__).parent.parent / "data" / "articles.csv"

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        articles = list(csv.DictReader(file))

    print("Welcome to NewsLens!")
    print(f"Total articles: {len(articles)}")

    print("\nArticles by source:")
    for source in sorted(set(article["source"] for article in articles)):
        count = sum(article["source"] == source for article in articles)
        print(f"{source}: {count}")

    print("\nEvents:")
    for event in sorted(set(article["event"] for article in articles)):
        print(f"- {event}")

    print("\nLoading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    print("Embedding model loaded!")

    for article in articles:
        if not article["text"].strip():
            raise ValueError(
                f"Article {article['article_id']} has no text."
            )

    texts = [article["text"] for article in articles]
    embeddings = model.encode(texts)

    print("\nSemantic Similarity Results:")

    events = sorted(set(article["event"] for article in articles))
    results = []
    for event in events:
        event_articles = [
            article for article in articles
            if article["event"] == event
        ]

        print(f"\n{event}")

        for article_a, article_b in combinations(event_articles, 2):
            index_a = articles.index(article_a)
            index_b = articles.index(article_b)

            similarity = cosine_similarity(
                [embeddings[index_a]],
                [embeddings[index_b]]
            )[0][0]
            results.append({
                "event": event,
                "source_a": article_a["source"],
                "source_b": article_b["source"],
                "similarity": round(float(similarity), 4)
            })
            print(
                f"{article_a['source']} - {article_b['source']}: "
                f"{similarity:.4f}"
            )
    output_path = Path(__file__).resolve().parent.parent / "data" / "similarity_results.csv"

    with open(output_path, "w", newline="", encoding="utf-8") as output_file:
        fieldnames = ["event", "source_a", "source_b", "similarity"]
        writer = csv.DictWriter(output_file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print(f"\nSimilarity results saved to: {output_path}")
    events = sorted(set(result["event"] for result in results))

    pairs = sorted(set(
        f"{result['source_a']} - {result['source_b']}"
        for result in results
    ))

    x = range(len(events))
    width = 0.25

    for i, pair in enumerate(pairs):
        values = [
            next(
                result["similarity"]
                for result in results
                if result["event"] == event
                and f"{result['source_a']} - {result['source_b']}" == pair
            )
            for event in events
        ]

        positions = [position + i * width for position in x]
        plt.bar(positions, values, width, label=pair)

    plt.xlabel("Events")
    plt.ylabel("Semantic Similarity")
    plt.title("Semantic Similarity Between News Sources")
    plt.xticks(
        [position + width for position in x],
        events,
        rotation=15,
        ha="right"
    )
    plt.ylim(0, 1)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path.parent / "similarity_chart.png")
    plt.show()
  
if __name__ == "__main__":
    main()
