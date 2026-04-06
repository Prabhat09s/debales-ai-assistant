from rag import build_db
from graph import build_graph

def main():
    print("Debales Assistant 🚀\n")

    db = build_db()
    graph = build_graph(db)

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        result = graph.invoke({
            "query": query,
            "db": db
        })

        print("\nBot:", result["answer"], "\n")

if __name__ == "__main__":
    main()