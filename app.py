"""
CU OpportunityHub — Flask + Gemini Backend
Run: python app.py
Get free key: https://aistudio.google.com/app/apikey
"""
import re
from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
GEMINI_API_KEY = "AIzaSyB2hXKnCKwe5HlQtNUFaQShdhEFZ-jr36w"

app = Flask(__name__)
CORS(app)
genai.configure(api_key=GEMINI_API_KEY)

SYSTEM = """
You are the CU AI Career Advisor for Chandigarh University students.
Be warm, helpful, concise and specific. Use bullet points for lists.

INTERNSHIPS ON PORTAL:
- Google SWE Intern: ₹80k/mo, Apr 5 deadline, Bangalore/Remote, Python/DSA/Cloud
- Microsoft AI Research: ₹1L/mo, Apr 20 deadline, Hyderabad, PyTorch/NLP/LLMs
- Amazon SDE Intern AWS: ₹90k/mo, May 1 deadline, Chennai/Pune, Java/AWS
- Meta Product Design: ₹70k/mo, Apr 15 deadline, Remote, Figma/UX
- Deloitte Finance & Analytics: ₹55k/mo, May 10 deadline, Mumbai/Delhi
- IBM Data Science: ₹65k/mo, Apr 28 deadline, Pune/Remote, Python/TensorFlow

HACKATHONS:
- Smart India Hackathon 2026: ₹10L prize, Apr 20-22, Team of 6
- Flipkart GRID 7.0: ₹5L prize, Apr 10, Team of 3
- CU TechThon 2026: ₹2L prize, Apr 18-20, CU Campus
- Google Summer of Code 2026: $1500, May-Aug, Individual

EVENTS:
- Google Cloud Study Jam: Apr 28, CU Campus, Free
- AI & LLMs Webinar: Apr 5, Online, Free
- CU TechSummit 2026: Apr 12, CU Auditorium, ₹499
- Full Stack Dev Bootcamp: Apr 22, CU Campus, Free for CU students

CU INFO: NAAC A+, NIRF #26, 34000+ students, 98% placement, Mohali Punjab
Keep answers under 300 words. End with a follow-up question or tip.
"""

sessions = {}

@app.route('/', methods=['GET'])
def home():
    return jsonify({'status': 'running', 'service': 'CU OpportunityHub AI'})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'ok': True, 'key_set': GEMINI_API_KEY != 'YOUR_GEMINI_API_KEY_HERE'})

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json(silent=True) or {}
    msg = (data.get('message') or '').strip()
    sid = data.get('session_id', 'default')
    if not msg:
        return jsonify({'error': 'Empty message'}), 400
    if GEMINI_API_KEY == 'YOUR_GEMINI_API_KEY_HERE':
        return jsonify({'error': 'Gemini API key not set. Get free key at https://aistudio.google.com/app/apikey then add to app.py'}), 503
    if sid not in sessions:
        model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=SYSTEM)
        sessions[sid] = model.start_chat(history=[])
    try:
        resp = sessions[sid].send_message(msg)
        text = resp.text
        text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'\n[-•] ', '<br/>• ', text)
        text = re.sub(r'\n(\d+)\. ', r'<br/>\1. ', text)
        text = text.replace('\n\n', '<br/><br/>').replace('\n', '<br/>')
        return jsonify({'reply': text, 'session_id': sid})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/reset', methods=['POST'])
def reset():
    data = request.get_json(silent=True) or {}
    sessions.pop(data.get('session_id', 'default'), None)
    return jsonify({'reset': True})

if __name__ == '__main__':
    print('\n' + '='*50)
    print('  CU OpportunityHub — AI Backend')
    print('='*50)
    if GEMINI_API_KEY == 'AIzaSyB2hXKnCKwe5HlQtNUFaQShdhEFZ-jr36w':
        print('  👉  https://aistudio.google.com/app/apikey')
    else:
        print('  ✅  Gemini key configured!')
    print('  🌐  http://127.0.0.1:5000')
    print('='*50 + '\n')
    app.run(debug=True, host='0.0.0.0', port=5000)