
# 🧠 Structured LLM Output with LangChain, Groq & Pydantic

This project demonstrates how to generate **structured, validated, and reliable outputs** from a Large Language Model (LLM) using **LangChain**, **Groq’s LLaMA 3.1 model**, and **output parsers** in Python.

It covers both **basic JSON parsing** and **schema-enforced parsing using Pydantic**, making LLM responses safer and production-ready.

---

## 🚀 Features

* Uses **Groq’s LLaMA 3.1 (8B Instant)** model via LangChain
* Securely loads API keys using environment variables
* Demonstrates:

  * Simple JSON output parsing
  * Strict schema validation using **Pydantic**
* Prevents malformed or unpredictable LLM outputs
* Clean, modular LangChain pipelines using the `|` operator

---

## 🛠️ Tech Stack

* **Python**
* **LangChain**
* **Groq LLM**
* **Pydantic**
* **python-dotenv**

---

## 📂 Project Overview

### 1️⃣ Simple JSON Output Parsing

* The model is instructed to return a JSON object with a fixed key (`answer`)
* The response is parsed using `SimpleJsonOutputParser`
* Useful for quick, lightweight structured responses

Example:

```json
{
  "answer": "New Delhi"
}
```

---

### 2️⃣ Custom Output Parsing with Pydantic

* A Pydantic model defines a strict schema
* The LLM must follow the schema exactly
* Output is validated and converted into a Python object automatically

Example schema:

```python
class Joke(BaseModel):
    setup: str
    punchline: str
```

This ensures:

* Correct field names
* Correct data types
* No missing or extra fields

---

## 🔐 Environment Setup

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

The API key is automatically loaded using `python-dotenv`.

---

## 📦 Installation

```bash
pip install langchain langchain-groq pydantic python-dotenv
```

---

## ▶️ How to Run

```bash
python file_name.py
```
# You need to setup .env file along with your groq API key init
Expected outputs:

* A structured JSON response for a factual question
* A validated joke object with `setup` and `punchline`

---

## 🧩 How It Works (High Level)

1. Prompt template defines **how the LLM should respond**
2. LLM generates output
3. Output parser:

   * Converts raw text → structured data
   * Validates format (with Pydantic)
4. Final response is returned as a Python object

---

## 💡 Why Use Output Parsers?

Without output parsers:

* LLM responses can be inconsistent
* Parsing becomes fragile
* Production usage is risky

With output parsers:

* Responses are predictable
* Validation is automatic
* Code becomes safer and cleaner

---

## 🎯 Ideal Use Cases

* AI agents
* Backend APIs powered by LLMs
* Automation workflows
* Production-grade GenAI applications

---

## 📌 Key Learning Outcomes

* Prompt engineering for structured output
* JSON parsing from LLM responses
* Schema enforcement using Pydantic
* Building clean LangChain pipelines

---

## 🤝 Contributing

Feel free to fork this repository, experiment with new schemas, or extend it with additional chains and parsers.

---

## 📄 License

This project is open-source and available for educational and experimental use.

