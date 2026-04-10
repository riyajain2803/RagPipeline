from app.graph.graph import build_graph


def main():
    graph = build_graph()

    query = input("Enter your query: ")

    result = graph.invoke({"query": query})

    print("\nAnswer:\n")
    print(result["answer"])


if __name__ == "__main__":
    main()
