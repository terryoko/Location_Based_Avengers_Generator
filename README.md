🎬 Location-Based Avengers Movie Title & Cast Generator

A Streamlit web app that generates creative Avengers-style movie titles and imagined cast lists based on a selected real-world location.
Powered by LangChain and OpenAI-compatible APIs (via OpenRouter).

🚀 Features

Select a real-world location from a dropdown

Automatically generates:

A movie title

A themed cast list with roles and reasons

Validates locations before generating output

Clean Streamlit UI

Uses modern LangChain Runnable pipelines

Supports OpenRouter / OpenAI-compatible APIs

📁 Project Structure
.
├── main.py               # Streamlit frontend
├── langchain_helper.py   # LangChain logic
├── requirements.txt      # Pinned dependencies
├── pyproject.toml        # Project metadata + deps
├── .gitignore
└── README.md

🧠 Requirements

Python 3.11+

Internet access (for API calls)

📦 Installation
1️⃣ Clone the repository
git clone https://github.com/yourusername/location-based-avengers-movie-title-and-cast-generator.git
cd location-based-avengers-movie-title-and-cast-generator

2️⃣ Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate     # Linux/macOS
# .venv\Scripts\activate      # Windows

3️⃣ Install dependencies

Using requirements.txt:

pip install -r requirements.txt


or using pyproject.toml:

pip install .

🔑 API Key Setup

This app uses OpenRouter.

Create a file named api_key.py:

OPENROUTER_API_KEY = "your_key_here"


▶️ Running the App

Start Streamlit:

streamlit run main.py


Then open the browser link it prints (usually http://localhost:8501
).

🛡️ Location Validation

Before generating results, the app checks whether a location is real using the model.
Invalid or prompt-injection style inputs are rejected.

🧪 Example Output

Location: Lagos, Nigeria

Movie: Avengers: Shadows of the Atlantic

Cast:

Genevieve Nnaji – Storm – Her emotional depth fits the role perfectly

Richard Mofe-Damijo – Nick Fury – Commanding leadership presence

Adesua Etomi – Scarlet Witch – Powerful emotional range

…

🛠️ Tech Stack

Streamlit

LangChain

OpenRouter

OpenAI-compatible APIs

Python 3.11+
