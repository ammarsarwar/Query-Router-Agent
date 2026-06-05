from graph import graph


def main():

    print("Query Router Agent")
    print("Type 'exit' to quit")

    while True:

        query = input("\nQuery: ")

        if query.lower() == "exit":
            break

        result = graph.invoke(
            {
                "query": query,
                "route": "",
                "answer": ""
            }
        )

        print("\n" + "=" * 60)
        print("ANSWER")
        print("=" * 60)

        print(result["answer"])


if __name__ == "__main__":
    main()