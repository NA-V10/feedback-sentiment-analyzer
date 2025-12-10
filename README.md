# 🎯 Feedback Sentiment Analyzer  
### 🚀 AI-powered feedback analysis with animated sentiment gauge, dashboard & ML suggestions  

The **Feedback Sentiment Analyzer** is a modern, user-friendly web application that helps website owners understand user feedback instantly.  
Using a hybrid ML + rule-based approach, the system determines whether feedback is **Positive**, **Negative**, or **Neutral**, and gives actionable **improvement suggestions**.

It also includes a **beautiful animated sentiment gauge**, a **dashboard with charts**, and a clean light UI using TailwindCSS.

---

## ✨ Features

### 🔍 Sentiment Analysis  
```code
- Classifies feedback as **Positive / Negative / Neutral**  
- Detects strong negative keywords like *slow, crash, bug, error, lag, not working*  
- Provides instant **custom suggestions**  
```
### 🌈 Animated Sentiment Gauge  
```code
- Semi-circle gauge animation  
- Needle movement based on ML confidence  
- Color-coded sentiment  
- Smooth transitions  
```
### 📊 Dashboard Analytics  
```code
- Built-in dashboard at `/dashboard`  
- Live-updating charts using Chart.js  
- Pie Chart → Sentiment distribution  
- Bar Chart → Sentiment counts  
```

### 🎨 Modern Interactive UI  
```code
- Glassmorphism card design  
- Soft animations  
- Fully responsive  
- TailwindCSS  
```
---

## 🛠️ Tech Stack

```code
| Layer | Technology |
|------|------------|
| **Backend** | Python, Flask |
| **ML Engine** | VADER Sentiment Analysis + Rule-based NLP |
| **Frontend** | HTML, TailwindCSS, JS |
| **Charts** | Chart.js |
| **UI Style** | Glassmorphism + Dynamic Animations |
```
---

## 📁 Project Structure

```code

feedback-sentiment-app/
│
├── app.py
├── requirements.txt
│
├── templates/
│ ├── index.html # Main UI + Gauge
│ └── dashboard.html # Analytics dashboard
│
└── static/
└── dashboard.js
```

---

## 🧪 Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/feedback-sentiment-analyzer.git
cd feedback-sentiment-analyzer
```
2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
3️⃣ Run the application
```bash
python app.py
```
4️⃣ Open in browser
```code
http://127.0.0.1:5000/
```

🧠 API Details
POST /analyze

Analyze user feedback.

✔ Request Body (JSON)
```json
{
  "feedback": "The website is slow and keeps crashing"
}
```
✔ Response Example
```json
{
  "sentiment": "Negative",
  "confidence": 0.95,
  "suggestion": "User reports crashes or bugs..."
}
```

🚧 Future Enhancements
```code

🔐 Admin login system

🗂️ Save feedback to database (SQLite / MongoDB)

📈 Time-series chart on dashboard

🌙 Dark Mode Toggle

📤 Export feedback as CSV

🤖 Replace VADER with DistilBERT for deeper NLP
```

📄 License

This project is open-source under the MIT License.
Feel free to fork, improve, and contribute!

👨‍💻 Author

Naveen (NA-V10)
AI + Full Stack Developer
Open-source Contributor

⭐ Contribute

Pull requests are welcome!
If you like this project, please ⭐ star the repo ❤️