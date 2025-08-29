# 🚀 Trailhead MVP

Trailhead MVP is a **personalized learning resource manager** that helps learners organize and track their study materials.  
Instead of scattered bookmarks, random PDFs, or forgotten links, Trailhead MVP provides a **centralized hub** where you can:

- Add resources (articles, videos, PDFs, links, etc.)
- Categorize them by skill/topic
- Track your learning progress (complete/incomplete)

This project is currently an **MVP (Minimum Viable Product)** and is being developed iteratively.

---

## 🎯 Problem Statement

Learners often struggle with:
- Keeping track of scattered study materials across different platforms.  
- Remembering what they’ve already completed and what’s pending.  
- Organizing resources in a way that’s searchable and skill-based.  

Trailhead MVP solves this by offering a simple, structured, and trackable way to **curate and progress through resources**.

---

## 🛠️ Tech Stack

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/)  
- **Database:** SQLite (via SQLAlchemy ORM)  
- **Frontend:** Basic HTML + CSS (to be expanded)  
- **Language:** Python 3.11  

---

## 📂 Project Structure
```bash
trailhead-mvp/
│── frontend/ # HTML/CSS files
│ └── index.html
│── main.py # FastAPI application
│── trailhead.db # SQLite database
│── requirements.txt # Python dependencies
│── .gitignore
│── README.md
```

---

## ⚡ Getting Started

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/trailhead-mvp.git
cd trailhead-mvp
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the app**
```bash
uvicorn main:app --reload
```

5. **Open in browser**
```cpp
http://127.0.0.1:8000
```

---

## 🚧 Current Status
✅ Add resources (title, URL)
✅ Store resources in SQLite database
✅ Basic frontend form
⚠️ No authentication yet
⚠️ Progress tracking is stubbed, not fully functional
⚠️ Minimal styling

---

## 📌 Roadmap
- Improve frontend UI/UX with Tailwind or React
- Implement user authentication (login/registration)
- Add progress tracking (mark complete/incomplete)
- Export resources to CSV/PDF
- Deploy online (Render/Heroku/Vercel/GitHub Pages)

---

## 🤝 Contributing
Contributions are welcome! Feel free to fork the repo and open a pull request.

---