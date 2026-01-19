import json
import os
import sys
from typing import List, Dict, Tuple

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load_test_questions(filepath: str = "tests/questions.json") -> List[Dict]:
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["test_questions"]


def evaluate_answer(answer: str, expected: str) -> bool:
    """Check if answer contains key information from expected answer."""
    answer_lower = answer.lower()
    expected_lower = expected.lower()

    synonyms = {
        "keyword": ["keyword", "statement", "word"],
        "statement": ["statement", "keyword", "command"],
        "upper_case": ["upper_case", "uppercase", "upper case", "capital"],
        "uppercase": ["uppercase", "upper_case", "upper case", "capital"],
        "using": ["using", "use", "with"],
        "use": ["use", "using", "with"],
    }

    key_terms = expected_lower.replace(",", " ").replace("(", " ").replace(")", " ").split()
    stop_words = {"a", "an", "the", "is", "are", "and", "or", "to", "for", "in", "on", "with", "as"}
    key_terms = [term for term in key_terms if term not in stop_words and len(term) > 2]

    if not key_terms:
        return True

    def term_matches(term, answer_text):
        """Check if term or its synonyms are in the answer."""
        if term in answer_text:
            return True
        # Check synonyms
        for syn in synonyms.get(term, []):
            if syn in answer_text:
                return True
        # Check partial match (term is substring of answer)
        return any(term in word or word in term for word in answer_text.split() if len(word) > 3)

    matches = sum(1 for term in key_terms if term_matches(term, answer_lower))
    match_ratio = matches / len(key_terms)

    return match_ratio >= 0.5


def run_evaluation(chatbot) -> Tuple[int, int, List[Dict]]:
    """
    Run evaluation on all test questions.

    Returns:
        Tuple of (correct_count, total_count, detailed_results)
    """
    questions = load_test_questions()
    results = []
    correct = 0

    for q in questions:
        try:
            response = chatbot.chat(q["question"], top_k=4)
            is_correct = evaluate_answer(response.answer, q["expected_answer"])

            if is_correct:
                correct += 1

            results.append({
                "id": q["id"],
                "question": q["question"],
                "expected": q["expected_answer"],
                "actual": response.answer[:500],  # Truncate long answers
                "correct": is_correct,
                "sources": [s.document for s in response.sources]
            })

            print(f"Q{q['id']}: {'✓' if is_correct else '✗'} - {q['question'][:50]}...")

        except Exception as e:
            results.append({
                "id": q["id"],
                "question": q["question"],
                "expected": q["expected_answer"],
                "actual": f"ERROR: {str(e)}",
                "correct": False,
                "sources": []
            })
            print(f"Q{q['id']}: ✗ - ERROR: {str(e)}")

    return correct, len(questions), results


def main():
    """Main evaluation function."""
    from dotenv import load_dotenv
    load_dotenv()

    print("=" * 60)
    print("RAG Chatbot Evaluation")
    print("=" * 60)

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY environment variable not set")
        print("Please create a .env file with your OpenAI API key")
        return

    from app.rag.chatbot import RAGChatbot

    print("\nInitializing chatbot...")
    chatbot = RAGChatbot()

    # Check if knowledge base is loaded
    if not chatbot.is_knowledge_base_loaded():
        print("Knowledge base not loaded. Ingesting documents...")
        docs, chunks = chatbot.ingest_knowledge_base()
        print(f"Ingested {docs} documents into {chunks} chunks")
    else:
        print(f"Knowledge base contains {chatbot.get_document_count()} chunks")

    print("\n" + "=" * 60)
    print("Running evaluation...")
    print("=" * 60 + "\n")

    correct, total, results = run_evaluation(chatbot)

    accuracy = (correct / total) * 100 if total > 0 else 0

    print("\n" + "=" * 60)
    print("EVALUATION RESULTS")
    print("=" * 60)
    print(f"Total Questions: {total}")
    print(f"Correct Answers: {correct}")
    print(f"Accuracy: {accuracy:.1f}%")
    print("=" * 60)

    # Save detailed results
    output_file = "tests/evaluation_results.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump({
            "total": total,
            "correct": correct,
            "accuracy": accuracy,
            "results": results
        }, f, indent=2, ensure_ascii=False)
    print(f"\nDetailed results saved to: {output_file}")

    if accuracy >= 95:
        print("\n✓ Accuracy target (95%+) ACHIEVED!")
    else:
        print(f"\n✗ Accuracy target (95%) not met. Current: {accuracy:.1f}%")


if __name__ == "__main__":
    main()
