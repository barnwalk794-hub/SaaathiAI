# SaaathiAI
# 🤖 Saathi AI - Bilingual Voice Assistant

> Your personal AI voice assistant in Hindi & English ⚡

## 📌 About

Saathi AI is a bilingual voice assistant that understands
and responds in both Hindi and English. Built using Python
with no PyAudio dependency - uses sounddevice instead!

## ✨ Features

- 🎤 **Voice Recognition** - Speak commands naturally
- 🔊 **Text to Speech** - Replies in Hindi and English
- 🌍 **Translation** - Switches between Hindi and English
- ⏰ **Time and Date** - Ask current time and date
- 🌤️ **Weather** - Get live weather information
- 📚 **Wikipedia Search** - Search any topic
- 😂 **Jokes** - Tell funny jokes
- 📷 **Camera** - Open camera with voice command
- 🛒 **Shopping** - Open Amazon with voice
- 🧠 **Memory System** - Remember important things
- 💬 **Conversation** - Emotional support replies
- 🌐 **YouTube** - Open YouTube with voice

## 🛠️ Tech Stack

- **Language:** Python
- **Libraries:**
  - SpeechRecognition - Voice input
  - pyttsx3 - Text to speech
  - sounddevice - Audio recording (no PyAudio!)
  - deep_translator - Hindi/English translation
  - wikipedia - Wikipedia search
  - pyjokes - Jokes
  - OpenCV - Camera
  - requests - Weather API

## 🚀 How to Run

1. Clone the repo:git clone https://github.com/barnwalk794-hub/saathi-ai

2. Install dependencies:pip install speechrecognition pyttsx3 deep-translator wikipedia pyjokes requests opencv-python sounddevice scipy numpy
3.3. Add Weather API key in code:
```python
api_key = 'your_openweathermap_api_key'
```

4. Run:python saathi_ai.py
 ## 🎤 Voice Commands

| Command | Action |
|---|---|
| "What is the time" | Tells current time |
| "What is the date" | Tells current date |
| "Speak Hindi" | Switches to Hindi |
| "Speak English" | Switches to English |
| "Open YouTube" | Opens YouTube |
| "Search Wikipedia [topic]" | Searches Wikipedia |
| "Tell me a joke" | Tells a joke |
| "Weather" | Gets weather info |
| "Open camera" | Opens camera |
| "Remember [something]" | Saves to memory |
| "Bye" | Exits assistant |

## 📁 Project Structure 
saathi-ai/

├── saathi_ai.py      # Main assistant code

├── memory.txt        # Saved memories

└── README.md

## 👩‍💻 Developer

**Khushi Kumari**
- B.Tech CSE-AI | GITA, Bhubaneswar
- GitHub: github.com/barnwalk794-hub

## ⭐ Show your support

Give a ⭐ if you like this project!

---
*Built with ❤️ using Python — No PyAudio needed!*
