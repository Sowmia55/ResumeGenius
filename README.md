# Resume Genius: AI-Powered Analyzer & Enhancer

Resume Genius is a web-based tool built with Python and Streamlit that leverages Google's Gemini Pro model to help users improve their resumes. It provides an ATS-friendliness score, compares resumes against job descriptions, and offers actionable suggestions for enhancement.

## ✨ Features

-   **ATS Friendliness Score:** Analyzes your resume and provides a score based on its compatibility with Applicant Tracking Systems.
-   **Job Description Matching:** Compares your resume against a specific job description to calculate a match score and identify missing keywords.
-   **AI-Powered Suggestions:** Get detailed feedback, including strengths, weaknesses, and actionable tips for improvement.
-   **Simple UI:** Easy-to-use interface to upload a resume (PDF/DOCX) and get instant analysis.
-   **Secure:** Your Google API key is stored locally in a `.env` file and is not exposed.

---

## 🚀 Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

Make sure you have the following installed:
-   Python 3.8+
-   `pip` (Python package installer)

### Installation & Setup

1.  **Clone the repository (or download the source code):**
    ```sh
    git clone https://github.com/your-username/resume-genius.git
    cd resume_genius
    ```

2.  **Create and activate a virtual environment:**
    This keeps your project dependencies isolated.

    *   On macOS/Linux:
        ```sh
        python3 -m venv venv
        source venv/bin/activate
        ```
    *   On Windows:
        ```sh
        python -m venv venv
        .\venv\Scripts\activate
        ```

3.  **Install the required packages:**
    ```sh
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    You will need a Google Gemini API key. You can obtain one from Google AI Studio.

    *   Create a file named `.env` in the root of the project directory (`resume_genius/`).
    *   Add your API key to the `.env` file as follows:
        ```env
        GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY_HERE"
        ```
    *   Replace `"YOUR_GOOGLE_API_KEY_HERE"` with your actual key. **Do not share this file or commit it to version control.**

---

## ▶️ Running the Application

Once the setup is complete, you can run the Streamlit application with the following command:

```sh
streamlit run app.py
```

Your web browser will automatically open a new tab with the Resume Genius application running locally.

---

## 📁 Project Structure

The project is organized into several files for clarity and maintainability:

```
resume_genius/
├── .env                # Stores the secret API key
├── README.md           # Project documentation (this file)
├── app.py              # Main Streamlit application file (UI)
├── prompts.py          # Contains the prompts for the Gemini model
├── requirements.txt    # Lists all Python dependencies
└── utils.py            # Helper functions (text extraction, API calls)
```

