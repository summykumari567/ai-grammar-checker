# AI Grammar Checker

An AI-powered Grammar Checker built using Python, Streamlit, and OpenAI. This application helps users improve their writing by correcting grammar, spelling, punctuation, and sentence structure in real time.

---

## Features

* Grammar Correction
* Spelling Correction
* Punctuation Fixes
* Sentence Structure Improvement
* Simple and User-Friendly Interface
* Fast AI-Powered Text Processing

---

## Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

## Project Structure

```text
ai-grammar-checker/
│
├── app.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── grammar.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/ai-grammar-checker.git
cd ai-grammar-checker
```

### Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure OpenAI API Key

Create a `.env` file in the project root directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Run the Application

```bash
streamlit run app.py
```

The application will start in your browser.

---

## Example

### Input

```text
I has completed my graduation and looking for jobs.
```

### Output

```text
I have completed my graduation and am looking for jobs.
```

---

## How It Works

1. User enters text in the Streamlit interface.
2. The text is sent to OpenAI GPT.
3. GPT analyzes grammar, spelling, and punctuation.
4. Corrected text is returned and displayed.
5. User can copy and reuse the improved text.

---

## Requirements

```txt
streamlit
openai
python-dotenv
```

---

## Future Enhancements

* Multiple Writing Styles
* Formal and Professional Rewriting
* Tone Detection
* Translation Support
* Grammar Score
* Download Corrected Text as PDF
* Browser Extension Integration

---

## Screenshots

Add application screenshots inside the `screenshots` folder.

Example:

```text
screenshots/demo.png
```

---

## Use Cases

* Students
* Job Seekers
* Content Writers
* Customer Support Executives
* Bloggers
* Business Professionals

---

## Learning Outcomes

This project demonstrates:

* OpenAI API Integration
* Prompt Engineering
* Python Application Development
* Streamlit UI Development
* Environment Variable Management
* AI-Powered Text Processing

---

## Author

Summy Kumari

GitHub: https://github.com/summykumari567

---

## License

This project is licensed under the MIT License.

Feel free to fork, modify, and use this project for learning and portfolio purposes.
