import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_pdf(content, question):

    try:

        prompt = f"""
        Answer the question ONLY using the
        information available in the document.

        DOCUMENT:
        {content}

        QUESTION:
        {question}
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
        ⚠️ AI service is currently busy.

        Please wait a minute and try again.
        """


def extract_skills(content):

    try:

        prompt = f"""
        Extract important:

        - Skills
        - Technologies
        - Tools
        - Programming Languages

        Return only a comma separated list.

        DOCUMENT:
        {content}
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
        AI skill extraction unavailable.
        Please try again later.
        """


def generate_summary(content):

    try:

        prompt = f"""
        Generate a concise professional
        summary of the document.

        DOCUMENT:
        {content}
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
        ⚠️ Summary generation unavailable.

        Please try again later.
        """


def ask_all_documents(documents, question):

    try:

        combined_content = ""

        for doc in documents:

            combined_content += f"""

            DOCUMENT:
            {doc.title}

            CONTENT:
            {doc.content}

            """

        prompt = f"""
        Use the uploaded documents below
        and answer the user's question.

        DOCUMENTS:

        {combined_content}

        QUESTION:

        {question}
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
        ⚠️ AI search is currently unavailable.

        Please try again later.
        """
