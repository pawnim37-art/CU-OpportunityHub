# 🎓 CU OpportunityHub v2
### Chandigarh University,UttarPradesh — Student Opportunity Portal
**Full-Stack | HTML + CSS + JS + Python Flask + Google Gemini AI**

---

## 📸 Preview

The website features:
- **real CU campus photo** (`cu.jpg`) as the hero background
- **Dark gold theme** inspired by the terracotta campus architecture
- Live countdown timers, notification system, deadline tracker
- AI Career Advisor powered by Google Gemini

---

## 📁 Project Structure

```
cu-portal-v2/
│
├── index.html        ← Full website (all sections, modals, AI panel)
├── style.css         ← Dark gold theme, animations, responsive layout
├── script.js         ← All JS — countdowns, tracker, notifications, AI, search
├── app.py            ← Python Flask backend + Google Gemini AI
├── requirements.txt  ← Python dependencies
├── cu.jpg            ← Your CU campus photo (KEEP IN SAME FOLDER)
└── README.md         ← This file
```



---

## ✨ Features

### 🏠 Hero Section
- Full-screen real CU campus background photo
- Animated live countdown cards (Google Intern, SIH, Cloud Study Jam)
- Stats bar with animated counters (248 internships, 36 hackathons, 94 events)
- Call-to-action buttons

### 🔔 Notification System
- Bell icon in navbar with live unread badge count
- 5 pre-loaded urgent notifications
- Color-coded by urgency (red = urgent, amber = deadline, green = new)
- Dismiss individual notifications or Mark All Read
- Counts persist in `localStorage`

### ⏱️ Deadline Tracker (Sortable Table)
- All 14 opportunities in one table — internships, hackathons, events
- Live countdown in every row (updates every second)
- Status badges — **Urgent** / **Closing Soon** / **Open**
- **Add Custom Deadline** — students add their own with a form
- Delete custom deadlines anytime
- Custom deadlines saved to `localStorage`

### 💼 Internships (6 listings)
| Company | Role | Stipend | Deadline |
|---------|------|---------|----------|
| Google | SWE Intern | ₹80,000/mo | Apr 5 |
| Microsoft | AI Research Intern | ₹1,00,000/mo | Apr 20 |
| Amazon | SDE Intern AWS | ₹90,000/mo | May 1 |
| Meta | Product Design Intern | ₹70,000/mo | Apr 15 |
| Deloitte | Finance & Analytics | ₹55,000/mo | May 10 |
| IBM | Data Science Intern | ₹65,000/mo | Apr 28 |

### ⚡ Hackathons (4 listings)
| Event | Prize | Date |
|-------|-------|------|
| Smart India Hackathon 2025 | ₹10 Lakh | Mar 20 |
| Flipkart GRID 7.0 | ₹5 Lakh | Apr 10 |
| CU TechThon 2025 | ₹2 Lakh | Apr 18 |
| Google Summer of Code | $1,500 | May–Aug |

### 📅 Tech Events (4 listings)
- Google Cloud Study Jam — Free, Mar 28
- AI & LLMs Webinar — Free, Apr 5
- CU TechFest 2026 — ₹499, Apr 12
- Full Stack Bootcamp — Free for CU, Apr 22

### 🔖 Save System
- Bookmark any card with the save icon
- View all saved in the **Saved** tab
- Persists across browser sessions via `localStorage`

### 🔍 Search & Filters
- Global search bar (searches name, company, domain)
- Filter by type: Internship / Hackathon / Event
- Filter by domain: Tech / AI-ML / Design / Finance
- Per-section filter tabs

### 📝 Apply Modal
- Full application form with CU Roll Number field
- Input validation (email, required fields)
- Confirmation toast on submit

### 🤖 AI Career Advisor (Gemini)
- Floating button + side panel
- Pre-loaded quick chips (best internships, SIH prep, resume help, AI/ML roadmap)
- Multi-turn conversation (session memory)
- Knows all portal listings, CU details, career advice
- Fallback message when backend is not running

### 📱 Fully Responsive
- Mobile, tablet, desktop layouts
- Hamburger menu on mobile
- Touch-friendly cards and modals

---

## 🚀 Setup & Run

### Step 1 — Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Get  FREE Gemini API Key
1. Go to 👉 [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"** — it's completely free
4. Copy the key (starts with `AIzaSy...`)

### Step 3 — Add API Key to `app.py`
Open `app.py` and find line 17:
```python
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
```
Replace with your actual key:
```python
GEMINI_API_KEY = "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXX"
```

### Step 4 — Run the Backend
```bash
python app.py
```
You should see:
```
══════════════════════════════════════════════════════
  🎓 CU OpportunityHub — AI Backend v2
══════════════════════════════════════════════════════
  ✅  Gemini API key configured
  🌐  http://127.0.0.1:5000
  💬  POST /chat | GET /health
══════════════════════════════════════════════════════
```

### Step 5 — Open the Website
Open `index.html` in your browser.

**Recommended:** Use VS Code with the **Live Server** extension for best experience.

> The frontend runs at `index.html`  
> The AI backend runs at `http://127.0.0.1:5000`  
> Both must be open at the same time for AI to work.

---

## 🌐 API Endpoints

| Method | Endpoint | Description | Body |
|--------|----------|-------------|------|
| GET | `/` | Service info | — |
| GET | `/health` | Health check | — |
| POST | `/chat` | Send message to Gemini AI | `{ "message": "...", "session_id": "..." }` |
| POST | `/reset` | Reset chat session | `{ "session_id": "..." }` |

### Example API Call
```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Which internships are best for CSE students?"}'
```

---

## 🎨 Design System

| Token | Value | Use |
|-------|-------|-----|
| `--gold` | `#E8B84B` | Primary accent, CTAs |
| `--bg` | `#09090f` | Main background |
| `--surface` | `#13131f` | Cards, panels |
| `--red` | `#E84B4B` | Urgent alerts |
| `--green` | `#10B981` | Open / success |
| `--amber` | `#F59E0B` | Closing soon |

**Fonts:** Inter (body) — loaded from Google Fonts

---

## 🛠️ Customisation Guide

### Change University Name
Search and replace `Chandigarh University` in `index.html` and `app.py`.

### Add New Internship / Hackathon / Event
1. Copy an existing card block in `index.html`
2. Change `data-id`, `data-domain`, company name, role, photo URL, deadline
3. Add the deadline entry in `script.js` inside the `DEADLINES` array

### Change Colors
Edit CSS variables at the top of `style.css` under `:root { }`.

### Add More Notifications
In `index.html`, copy a `.notif-item` block inside `#notifList` and update `data-id`.
Update the initial count in `script.js`: `let notifCount = 5;` → change to your count.

### Change AI Personality
Edit the `SYSTEM_PROMPT` string in `app.py` to adjust the AI's knowledge and tone.

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS,JavaScript |
| Backend | Python , Flask |
| AI | Google Gemini |
| Fonts | Google Fonts (Inter) |
| Photos |cu.jpg`|
| Storage | Browser `localStorage` |
| CORS | Flask-CORS |

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| AI not responding | Make sure `python app.py` is running and Gemini key is set |
| Campus photo not showing | Make sure `cu.jpg` is in the same folder as `index.html` |
| CORS error in browser | Make sure Flask is running at port 5000; check browser console |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Port 5000 already in use | Change `port=5000` to `port=5001` in `app.py` and update `BACKEND` in `script.js` |

---

## 📞 Contact — Chandigarh University,UttarPradesh

- 📍 Parsandhan,Nawabganj,Unnao, UttarPradesh
- 📞 +91-160-3051003
- ✉️ info@cumail.in
- 🌐 [www.cuchd.in](https://www.cuchd.in)

---

