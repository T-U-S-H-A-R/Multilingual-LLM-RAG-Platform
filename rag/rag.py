
import random
import pyttsx3
import sys

from colorama import Fore, Style, init

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM


# ============================================================
# INITIALIZE
# ============================================================

init(autoreset=True)

try:

    engine = pyttsx3.init()

    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

except Exception as e:

    engine = None

    print(
        Fore.YELLOW +
        f"Voice initialization warning: {e}"
    )


# ============================================================
# RANDOM JARVIS MESSAGES
# ============================================================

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


# ============================================================
# SPEAK FUNCTION
# ============================================================

def speak(category):

    message = random.choice(messages[category])

    print(
        Fore.CYAN +
        "🔊 " + message +
        Style.RESET_ALL
    )

    if engine is not None:

        try:

            engine.say(message)
            engine.runAndWait()

        except Exception as e:

            print(
                Fore.YELLOW +
                f"Voice warning: {e}"
            )


# ============================================================
# ERROR FUNCTION
# ============================================================

def stop_program(message):

    print(
        Fore.RED +
        "\n❌ " + str(message)
    )

    input(
        Fore.YELLOW +
        "\nPress ENTER to close..."
    )

    sys.exit(1)


# ============================================================
# HEADER
# ============================================================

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


# ============================================================
# 1. VECTOR DATABASE
# ============================================================

VECTOR_PATH = "vectorstore"

print(
    Fore.YELLOW +
    "\n📂 Loading vector database..."
)

try:

    embeddings = HuggingFaceEmbeddings(

        model_name=
        "sentence-transformers/all-MiniLM-L6-v2"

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

except Exception as e:

    stop_program(
        f"FAISS database loading error!\n{e}"
    )


# ============================================================
# 2. RETRIEVER
# ============================================================

try:

    retriever = vectorstore.as_retriever(

        search_kwargs={
            "k": 4
        }

    )

    print(
        Fore.GREEN +
        "✔ Retriever ready!"
    )

except Exception as e:

    stop_program(
        f"Retriever initialization error!\n{e}"
    )


# ============================================================
# 3. LLM - OLLAMA
# ============================================================

print(
    Fore.YELLOW +
    "\n🧠 Loading Llama 3..."
)

try:

    llm = OllamaLLM(

        model="llama3:latest",

        temperature=0.2

    )

    # Check Ollama connection and model availability
    llm.invoke("Reply with only the word READY.")

    print(
        Fore.GREEN +
        "✔ Llama 3 ready!"
    )

except Exception as e:

    stop_program(
        f"Ollama connection error!\n{e}"
    )


# ============================================================
# 4. SOURCE INFORMATION
# ============================================================

def show_sources(docs):

    print(
        Fore.YELLOW +
        "\n📚 SOURCES:"
    )

    if not docs:

        print(
            Fore.RED +
            "No sources found."
        )

        return

    for i, doc in enumerate(docs, 1):

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get(
            "page",
            None
        )

        file_type = doc.metadata.get(
            "type",
            "document"
        )

        print(
            Fore.CYAN +
            f"\n[{i}] Source: {source}"
        )

        print(
            Fore.CYAN +
            f"    Type: {file_type}"
        )

        if page is not None:

            try:

                page = int(page) + 1

            except (ValueError, TypeError):
                pass

            print(
                Fore.CYAN +
                f"    Page: {page}"
            )

        print(
            Fore.WHITE +
            "    Content preview: " +
            doc.page_content[:180].replace("\n", " ")
        )


# ============================================================
# 5. QUESTION FUNCTION
# ============================================================

def ask_question(question):

    print(
        Fore.MAGENTA +
        "\n🔎 Searching document..."
    )

    speak("search")

    try:

        docs = retriever.invoke(question)

    except Exception as e:

        print(
            Fore.RED +
            f"Retrieval error: {e}"
        )

        return (
            "I could not retrieve information from the knowledge base.",
            []
        )

    print(
        Fore.GREEN +
        f"✔ Relevant chunks found: {len(docs)}"
    )

    if not docs:

        return (
            "I could not find this information in the document.",
            []
        )

    # Build context
    context = "\n\n".join(

        [
            doc.page_content
            for doc in docs
        ]

    )

    # Prompt
    prompt = f"""
You are JARVIS, an intelligent AI assistant.

Your task is to answer the user's question
using the retrieved document context.

RULES:

1. Use ONLY the information available in CONTEXT.
2. Do not invent facts or information.
3. If the answer is unavailable, say:
   "I could not find this information in the document."
4. Give a clear and structured answer.
5. Avoid unnecessary repetition.
6. Answer in the same language as the user's question.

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

    try:

        answer = llm.invoke(prompt)

        return answer.strip(), docs

    except Exception as e:

        print(
            Fore.RED +
            f"LLM generation error: {e}"
        )

        return (
            "JARVIS could not generate an answer. Please check Ollama.",
            docs
        )


# ============================================================
# 6. CHAT SYSTEM
# ============================================================

def chat():

    print(
        Fore.GREEN +
        Style.BRIGHT +
        "\n✔ JARVIS RAG SYSTEM READY!"
    )

    print(
        Fore.WHITE +
        "\nAsk questions about your uploaded document."
    )

    print(
        Fore.YELLOW +
        "\nCommands: exit / quit / bye"
    )

    while True:

        print(
            Fore.CYAN +
            "\n────────────────────────────────────────"
        )

        question = input(
            Fore.WHITE +
            "\n👤 You: "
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
                "\nJARVIS: Goodbye!"
            )

            break

        # Ask question
        answer, docs = ask_question(question)

        # Display answer
        print(
            Fore.GREEN + Style.BRIGHT +
            "\n🤖 JARVIS:"
        )

        print(
            Fore.WHITE +
            answer
        )

        # Display sources
        show_sources(docs)

        print(
            Fore.CYAN +
            "\n────────────────────────────────────────"
        )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    try:

        chat()

    except KeyboardInterrupt:

        print(
            Fore.YELLOW +
            "\n\nJARVIS interrupted by user."
        )

    finally:

        if engine is not None:

            try:
                engine.stop()

            except Exception:
                pass
