from ingest import load_documents, split_documents
from rag_pipeline import build_vectorstore, get_retriever
from planner import generate_plan, format_plan, analyze_prereq
from evaluator import run_evaluation


def format_output(answer, docs):
    print("\n==============================")
    print("Answer / Plan:\n", answer)

    print("\nWhy (requirements/prereqs satisfied):")
    print("Based on retrieved catalog data")

    print("\nCitations:")
    seen = set()
    for doc in docs:
        src = doc.metadata.get("source", "unknown")
        if src not in seen:
            print("-", src)
            seen.add(src)

    print("\nClarifying Questions:")
    print("- What courses have you completed?")
    print("- What is your target program?")

    print("\nAssumptions / Not in catalog:")
    print("- Limited dataset")
    print("==============================\n")


def main():
    # -------------------------------
    # COURSE PLAN DEMO
    # -------------------------------
    completed = ["CS101"]

    catalog = {
        "CS102": "CS101",
        "CS201": "CS102",
        "CS202": "CS102",
        "CS301": "CS201",
        "CS302": "CS201",
        "CS303": "CS201",
        "CS304": "CS202",
        "CS305": "CS202"
    }

    print("\n==============================")
    plan, reasons = generate_plan(completed, catalog)
    formatted_plan = format_plan(plan, reasons)
    print(formatted_plan)
    print("==============================\n")

    # -------------------------------
    # RAG PIPELINE
    # -------------------------------
    print("Loading documents...")
    docs = load_documents()

    print("Splitting...")
    chunks = split_documents(docs)

    print("Building vector DB...")
    vectordb = build_vectorstore(chunks)

    retriever = get_retriever(vectordb)

    queries = [
        "Can I take CS301 after CS101?",
        "Can I take CS201 after CS101?",
        "What do I need before CS301?"
    ]

    for q in queries:
        retrieved_docs = retriever.invoke(q)
        answer = analyze_prereq(q, retrieved_docs)
        format_output(answer, retrieved_docs)

    # -------------------------------
    # EVALUATION
    # -------------------------------
    run_evaluation(lambda q: analyze_prereq(q, retriever.invoke(q)))


if __name__ == "__main__":
    main()