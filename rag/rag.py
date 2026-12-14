import random
import pyttsx3

from colorama import Fore, Style, init

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM


# ==========================================
# INITIALIZE
# ==========================================

init(autoreset=True)

engine = pyttsx3.init()

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


# ==========================================
# RANDOM JARVIS MESSAGES
# ==========================================

messages = {
    "start": [
        "JARVIS RAG assistant is online.",
        "JARVIS system initialized successfully.",
        "Welcome. JARVIS is ready."
    ],

    "search": [
        "Searching the document.",
        "Searching the knowledge base.",
        "Finding relevant information."
    ],

    "thinking": [
        "Analyzing the retrieved information.",
        "Processing the relevant document content.",
        "Generating the answer."
    ],

    "goodbye": [
        "Goodbye. JARVIS shutting down.",
        "See you later.",
        "JARVIS going offline."
    ]
}


def speak(category):

    message = random.choice(messages[category])

    print(
        Fore.CYAN +
        "🔊 " + message +
        Style.RESET_ALL
    )

    engine.say(message)
    engine.runAndWait()


# ==========================================
# HEADER
# ==========================================

print(
    Fore.BLUE + Style.BRIGHT +
    "\n=========================================="
)

print(
    Fore.BLUE + Style.BRIGHT +
    "          🤖 JARVIS RAG ASSISTANT"
)

print(
    Fore.BLUE + Style.BRIGHT +
    "=========================================="
)

speak("start")


# ==========================================
# 1. VECTOR DATABASE
# ==========================================

VECTOR_PATH = "vectorstore"

print(
    Fore.YELLOW +
    "\n📂 Loading vector database..."
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    VECTOR_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

print(
    Fore.GREEN +
    "✔ Vector database loaded!"
)


# ==========================================
# 2. RETRIEVER
# ==========================================

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)

print(
    Fore.GREEN +
    "✔ Retriever ready!"
)


# ==========================================
# 3. LLM
# ==========================================

print(
    Fore.YELLOW +
    "\n🧠 Loading Llama 3..."
)

llm = OllamaLLM(
    model="llama3:latest"
)

print(
    Fore.GREEN +
    "✔ Llama 3 ready!"
)


# ==========================================
# 4. QUESTION FUNCTION
# ==========================================

def ask_question(question):

    print(
        Fore.MAGENTA +
        "\n🔎 Searching document..."
    )

    speak("search")

    docs = retriever.invoke(question)

    print(
        Fore.GREEN +
        f"✔ Relevant chunks found: {len(docs)}"
    )

    context = "\n\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    prompt = f"""
You are JARVIS, an intelligent AI assistant.

Answer the user's question using ONLY the
information provided in the context.

If the answer is not available in the context,
say:

"I could not find this information in the document."

Do not make up information.

Keep the answer clear and easy to understand.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    print(
        Fore.YELLOW +
        "\n🧠 Generating answer..."
    )

    speak("thinking")

    answer = llm.invoke(prompt)

    return answer, docs


# ==========================================
# 5. CHAT
# ==========================================

if __name__ == "__main__":

    while True:

        print(
            Fore.CYAN +
            "\n────────────────────────────────────────"
        )

        question = input(
            Fore.WHITE +
            "👤 You: "
        ).strip()

        # Empty input
        if not question:
            print(
                Fore.RED +
                "❌ Please enter a question."
            )
            continue

        # Exit
        if question.lower() in [
            "exit",
            "quit",
            "bye"
        ]:

            speak("goodbye")

            print(
                Fore.BLUE +
                "\nJARVIS: Goodbye! 👋"
            )

            break

        # Ask question
        answer, docs = ask_question(question)

        print(
            Fore.GREEN + Style.BRIGHT +
            "\n🤖 JARVIS:"
        )

        print(
            Fore.WHITE +
            answer
        )

        # ==================================
        # SOURCES
        # ==================================

        print(
            Fore.YELLOW +
            "\n📚 Sources:"
        )

        for i, doc in enumerate(docs, 1):

            page = doc.metadata.get(
                "page",
                "Unknown"
            )

            if isinstance(page, int):
                page = page + 1

            print(
                Fore.CYAN +
                f"   [{i}] Page {page}"
            )
            

        print(
            Fore.CYAN +
            "────────────────────────────────────────"
        )