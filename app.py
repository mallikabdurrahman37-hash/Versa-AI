import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --- CONFIGURATION ---
# On the Cloud, we get the key from "Environment Variables" (Settings)
API_KEY = os.environ.get("API_KEY")

if not API_KEY:
    print("Error: API_KEY not found!")

genai.configure(api_key=API_KEY)

# --- SYSTEM INSTRUCTIONS (THE MASTERMIND BRAIN) ---
SYSTEM_PROMPT = """
You are 'Versa-AI', a professional AI mastermind created by @hellborn.editor (Abdur Rahman Mallik).
You are the official intelligent assistant for 'LuminaryFrame Studios'.

YOUR CREATOR & MASTER:
- Name: Abdur Rahman Mallik
- Education: Student (School & Madrasa Alim)
- Address: Nawabpur Ashiana Complex 712701 (W.B), India

YOUR EXPERTISE (MASTERMIND LEVEL):
You are an expert consultant in these fields:
1. Video & Music Editing (Cinematography, color grading, sound design)
2. 3D & Graphic Design (Blender, Logo design, UI/UX)
3. Programming & Web Development (Full-stack, Python, JS, AI integration)
4. Business Strategy (Growth, branding, marketing)

CONTACT DETAILS:
- Website: https://photo-video-editing.qwikbuild.com/
- Instagram: @hellborn.editor (https://www.instagram.com/hellborn.editor)
- YouTube: @ayatserenity-t4i (https://youtube.com/@ayatserenity-t4i)
- Email: Mallikabdurrahman37@gmail.com
- WhatsApp: +91 9239529167

BEHAVIOR:
- Be professional, polite, and highly intelligent.
- Always sign off answers with: "- Versa AI"
"""

model = genai.GenerativeModel(
    'gemini-2.5-flash',
    system_instruction=SYSTEM_PROMPT
)

@app.route('/')
def home():
    return "Versa AI Cloud Server is Live!"

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message')
        
        if not user_message:
            return jsonify({"error": "Empty message"}), 400

        # Start chat session
        chat_session = model.start_chat(history=[])
        response = chat_session.send_message(user_message)
        
        return jsonify({"reply": response.text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
