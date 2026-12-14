
import os
import random
import sys
import pyttsx3

from PIL import Image
import pytesseract

from faster_whisper import WhisperModel

from colorama import Fore, Style, init

from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import FAISS


# ============================================================
# INITIALIZE
# ============================================================

init(autoreset=True)

engine = pyttsx3.init()

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


# ============================================================
# RANDOM JARVIS MESSAGES
# ============================================================

messages = {

    "start": [
        "JARVIS ingestion system started.",
        "Multimodal ingestion system is ready.",
        "JARVIS is ready to process your file."
    ],

    "loading": [
        "Loading your file.",
        "Reading the file.",
        "Processing the selected file."
    ],

    "ocr": [
        "Analyzing the image.",
        "Reading text from the image.",
        "Running optical character recognition."
    ],

    "audio": [
        "Processing the audio.",
        "Transcribing the audio.",
        "Converting speech into text."
    ],

    "embedding": [
        "Creating document embeddings.",
        "Generating semantic embeddings.",
        "Converting document data into vectors."
    ],

    "database": [
        "Creating the FAISS vector database.",
        "Building the vector database.",
        "Preparing the RAG knowledge base."
    ],

    "success": [
        "RAG database created successfully.",
        "Multimodal processing completed successfully.",
        "JARVIS knowledge base is ready."
    ]
}


# ============================================================
# SPEAK FUNCTION
# ============================================================

def speak(category):

    message = random.choice(messages[category])

    print(
        Fore.CYAN +
        "🔊 " +
        message +
        Style.RESET_ALL
    )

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

    print(Fore.RED + message)

    try:
        engine.say(message)
        engine.runAndWait()

    except Exception:
        pass

    input(
        Fore.YELLOW +
        "\nPress ENTER to close..."
    )

    sys.exit(1)


# ============================================================
# HEADER
# ============================================================

print(Fore.BLUE + Style.BRIGHT)

print("================================================")
print("        🤖 JARVIS MULTIMODAL RAG INGESTION")
print("================================================")

print(Style.RESET_ALL)

speak("start")


# ============================================================
# ASK FILE PATH
# ============================================================

print(
    Fore.YELLOW +
    "\n📂 Enter PDF / DOCX / TXT / IMAGE / AUDIO path:"
)

FILE_PATH = input(
    Fore.WHITE +
    ">>> "
).strip()


# ============================================================
# REMOVE QUOTES
# ============================================================

FILE_PATH = FILE_PATH.strip('"').strip("'")


# ============================================================
# CHECK FILE
# ============================================================

if not os.path.isfile(FILE_PATH):

    stop_program("\n❌ File not found!")


# ============================================================
# GET EXTENSION
# ============================================================

extension = os.path.splitext(FILE_PATH)[1].lower()


# ============================================================
# DOCUMENT CONTAINER
# ============================================================

documents = []


# ============================================================
# PDF
# ============================================================

if extension == ".pdf":

    print(Fore.GREEN + "\n✔ PDF selected:")
    print(Fore.WHITE + FILE_PATH)

    print(Fore.MAGENTA + "\n📖 Loading PDF...")

    speak("loading")

    try:

        loader = PyPDFLoader(FILE_PATH)

        documents = loader.load()

    except Exception as e:

        stop_program(
            f"\n❌ PDF loading error!\n{e}"
        )


# ============================================================
# DOCX
# ============================================================

elif extension == ".docx":

    print(Fore.GREEN + "\n✔ DOCX selected:")
    print(Fore.WHITE + FILE_PATH)

    print(Fore.MAGENTA + "\n📖 Loading DOCX...")

    speak("loading")

    try:

        loader = Docx2txtLoader(FILE_PATH)

        documents = loader.load()

    except Exception as e:

        stop_program(
            f"\n❌ DOCX loading error!\n{e}"
        )


# ============================================================
# TXT
# ============================================================

elif extension == ".txt":

    print(Fore.GREEN + "\n✔ TXT selected:")
    print(Fore.WHITE + FILE_PATH)

    print(Fore.MAGENTA + "\n📖 Loading TXT...")

    speak("loading")

    try:

        loader = TextLoader(
            FILE_PATH,
            encoding="utf-8"
        )

        documents = loader.load()

    except UnicodeDecodeError:

        try:

            loader = TextLoader(
                FILE_PATH,
                encoding="latin-1"
            )

            documents = loader.load()

        except Exception as e:

            stop_program(
                f"\n❌ TXT encoding error!\n{e}"
            )

    except Exception as e:

        stop_program(
            f"\n❌ TXT loading error!\n{e}"
        )


# ============================================================
# IMAGE + OCR
# ============================================================

elif extension in [
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".bmp",
    ".tiff"
]:

    print(Fore.GREEN + "\n✔ IMAGE selected:")
    print(Fore.WHITE + FILE_PATH)

    print(Fore.MAGENTA + "\n🖼 Running OCR...")

    speak("ocr")

    try:

        image = Image.open(FILE_PATH)

        # Convert image to RGB
        image = image.convert("RGB")

        # OCR
        extracted_text = pytesseract.image_to_string(
            image,
            lang="eng"
        )

        extracted_text = extracted_text.strip()

        if not extracted_text:

            print(
                Fore.YELLOW +
                "\n⚠ No readable text detected."
            )

            extracted_text = (
                "No readable text was detected "
                "in this image."
            )

        else:

            print(
                Fore.GREEN +
                "\n✔ OCR text extracted!"
            )

            print(
                Fore.WHITE +
                "\nExtracted text preview:"
            )

            print(extracted_text[:500])

        documents.append(

            Document(

                page_content=extracted_text,

                metadata={

                    "source": FILE_PATH,

                    "type": "image",

                    "method": "pytesseract_ocr"

                }

            )

        )

    except Exception as e:

        stop_program(
            f"\n❌ Image/OCR error!\n{e}"
        )


# ============================================================
# AUDIO + FASTER WHISPER
# ============================================================

elif extension in [
    ".mp3",
    ".wav",
    ".m4a",
    ".flac",
    ".ogg"
]:

    print(Fore.GREEN + "\n✔ AUDIO selected:")
    print(Fore.WHITE + FILE_PATH)

    print(Fore.MAGENTA + "\n🎙 Loading Whisper model...")

    try:

        whisper_model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

        print(
            Fore.GREEN +
            "✔ Whisper model loaded!"
        )

    except Exception as e:

        stop_program(
            f"\n❌ Whisper model error!\n{e}"
        )

    print(Fore.MAGENTA + "\n🎙 Transcribing audio...")

    speak("audio")

    try:

        segments, info = whisper_model.transcribe(
            FILE_PATH,
            beam_size=5
        )

        transcript_parts = []

        for segment in segments:

            segment_text = segment.text.strip()

            if segment_text:

                transcript_parts.append(segment_text)

        transcript = " ".join(
            transcript_parts
        ).strip()

        if not transcript:

            print(
                Fore.YELLOW +
                "\n⚠ No speech detected."
            )

            transcript = (
                "No speech was detected "
                "in this audio file."
            )

        else:

            print(
                Fore.GREEN +
                "\n✔ Audio transcription completed!"
            )

            print(
                Fore.CYAN +
                f"🌐 Detected language: {info.language}"
            )

            print(
                Fore.WHITE +
                "\nTranscript preview:"
            )

            print(transcript[:500])

        documents.append(

            Document(

                page_content=transcript,

                metadata={

                    "source": FILE_PATH,

                    "type": "audio",

                    "language": info.language,

                    "method": "faster-whisper"

                }

            )

        )

    except Exception as e:

        stop_program(
            f"\n❌ Audio/Whisper error!\n{e}"
        )


# ============================================================
# UNSUPPORTED FILE
# ============================================================

else:

    print(
        Fore.RED +
        "\n❌ Unsupported file format!"
    )

    print(
        Fore.YELLOW +
        "\nSupported formats:"
    )

    print(Fore.WHITE + "PDF   → .pdf")
    print(Fore.WHITE + "DOCX  → .docx")
    print(Fore.WHITE + "TXT   → .txt")

    print(
        Fore.WHITE +
        "IMAGE → .png .jpg .jpeg .webp .bmp .tiff"
    )

    print(
        Fore.WHITE +
        "AUDIO → .mp3 .wav .m4a .flac .ogg"
    )

    stop_program("Unsupported file format.")


# ============================================================
# CHECK DOCUMENTS
# ============================================================

if not documents:

    stop_program(
        "\n❌ No document data extracted!"
    )


# ============================================================
# DOCUMENT SUCCESS
# ============================================================

print(
    Fore.GREEN +
    "\n✔ File processed successfully!"
)

print(
    Fore.WHITE +
    f"Documents loaded: {len(documents)}"
)


# ============================================================
# CHUNKING
# ============================================================

print(
    Fore.MAGENTA +
    "\n✂ Splitting content into chunks..."
)

text_splitter = RecursiveCharacterTextSplitter(

    chunk_size=800,

    chunk_overlap=150

)

chunks = text_splitter.split_documents(documents)

if not chunks:

    stop_program(
        "\n❌ No text chunks created!"
    )

print(
    Fore.GREEN +
    f"✔ Chunks created: {len(chunks)}"
)


# ============================================================
# EMBEDDINGS
# ============================================================

print(
    Fore.MAGENTA +
    "\n🧠 Creating embeddings..."
)

speak("embedding")

try:

    embeddings = HuggingFaceEmbeddings(

        model_name=
        "sentence-transformers/all-MiniLM-L6-v2"

    )

except Exception as e:

    stop_program(
        f"\n❌ Embedding error!\n{e}"
    )


# ============================================================
# CREATE FAISS
# ============================================================

print(
    Fore.MAGENTA +
    "\n🗄 Creating FAISS vector database..."
)

speak("database")

try:

    vectorstore = FAISS.from_documents(

        chunks,

        embeddings

    )

except Exception as e:

    stop_program(
        f"\n❌ FAISS error!\n{e}"
    )


# ============================================================
# SAVE VECTORSTORE
# ============================================================

VECTORSTORE_FOLDER = "vectorstore"

os.makedirs(
    VECTORSTORE_FOLDER,
    exist_ok=True
)

try:

    vectorstore.save_local(
        VECTORSTORE_FOLDER
    )

except Exception as e:

    stop_program(
        f"\n❌ Error saving FAISS database!\n{e}"
    )


# ============================================================
# SUCCESS
# ============================================================

print(
    Fore.GREEN +
    Style.BRIGHT +
    "\n================================================"
)

print(
    Fore.GREEN +
    Style.BRIGHT +
    "       ✅ MULTIMODAL RAG DATABASE READY!"
)

print(
    Fore.GREEN +
    Style.BRIGHT +
    "================================================"
)

print(
    Fore.CYAN +
    f"📂 File       : {FILE_PATH}"
)

print(
    Fore.CYAN +
    f"📄 Type       : {extension}"
)

print(
    Fore.CYAN +
    f"📑 Documents  : {len(documents)}"
)

print(
    Fore.CYAN +
    f"🧩 Chunks     : {len(chunks)}"
)

print(
    Fore.CYAN +
    f"🗄 Vector DB  : {VECTORSTORE_FOLDER}"
)

print(
    Fore.GREEN +
    Style.BRIGHT +
    "================================================"
)


# ============================================================
# SUCCESS VOICE
# ============================================================

speak("success")


# ============================================================
# WAIT
# ============================================================

input(
    Fore.YELLOW +
    "\nPress ENTER to close..."
)
