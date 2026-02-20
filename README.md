# Library-Assistant-Chatbot
Library Assistant Chatbot built with Flask, SQLite, and NLP (TF-IDF + Cosine Similarity). It enables smart book search, intelligent recommendations, and policy assistance through a modern chatbot interface. Full-stack project with REST API integration and deployment-ready configuration.

#  Library Assistant Chatbot

An advanced full-stack web application that uses Natural Language Processing (NLP) to intelligently search, recommend, and manage books from a digital library system.

This project demonstrates backend development, database integration, NLP implementation, API design, and deployment readiness in a real-world application.

---

## 🚀 Project Overview

The AI Library Assistant Chatbot allows users to:

* Search books using natural language
* Get intelligent book recommendations
* Check availability status
* View borrowing policies
* Interact with a modern chatbot-style interface

Unlike basic keyword search systems, this project implements **TF-IDF vectorization and Cosine Similarity** to understand user queries and match them with the most relevant books.

---

## 🧠 How It Works (Technical Explanation)

1. All book descriptions are stored in a SQLite database.
2. When a user sends a message:

   * The query is vectorized using TF-IDF.
   * Cosine similarity compares it with book descriptions.
   * The most relevant book is selected.
3. Flask API processes and returns a JSON response.
4. The frontend dynamically displays chatbot messages using JavaScript.

This creates a lightweight AI-powered recommendation engine.

---

## 🛠️ Tech Stack

### Backend

* Python
* Flask (REST API)
* SQLite
* Scikit-learn (TF-IDF + Cosine Similarity)
* NumPy

### Frontend

* HTML5
* CSS3
* JavaScript (Fetch API)

### Deployment

* Render-ready configuration (`render.yaml`)

---

## ✨ Key Features

✅ NLP-based Smart Search
✅ AI-style Book Recommendation
✅ SQLite Database Integration
✅ REST API Architecture
✅ Modern Chatbot UI
✅ Production-ready Structure
✅ Cloud Deployment Ready

---

## 📂 Project Structure

```
library-assistant-advanced/
│
├── app.py
├── library.db
├── requirements.txt
├── render.yaml
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/library-assistant-ai.git
cd library-assistant-ai
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🌐 Deployment (Render)

This project includes a `render.yaml` file for easy cloud deployment.

Steps:

1. Push to GitHub
2. Create new Web Service in Render
3. Connect repository
4. Deploy automatically

---

## 📊 Example Queries

* "Recommend a book about AI"
* "Python programming guide"
* "Suggest web development book"
* "Is deep learning available?"
* "Library borrowing policy"

---

## 🎯 Learning Outcomes

Through this project, I implemented:

* Real-world NLP search logic
* Database design and management
* Backend API development
* Full-stack integration
* Similarity-based recommendation systems
* Deployment workflow

---

## 🔮 Future Improvements

* OpenAI GPT API integration
* User authentication system
* Borrow/Return tracking
* Admin dashboard
* MySQL production database
* Docker containerization

---

## 👨‍💻 Author

Developed by:Mahima Mane


---


