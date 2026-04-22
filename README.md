# edu-mindmap-generator
An AI-powered Mind Map Generator for Class 12 NCERT (PCM) using Gemini API and Tkinter.


# AI NCERT Study Buddy

An intelligent study tool for Class 12 Science students. This application automates the process of creating Mind Maps directly from **NCERT PDFs** using Google's Gemini AI.

## How it Works
1. **Chapter Selection:** User selects a chapter from Physics, Chemistry, or Maths (PCM).
2. **Automated Retrieval:** The app fetches the respective NCERT PDF via stored Google Drive links.
3. **AI Processing:** The PDF content is sent to the **Gemini API**.
4. **Output:** - Gemini generates concise **Short Notes**.
   - These notes are then transformed into a structured **Mind Map** for quick revision.

##  Key Features
* **Built-in Database:** Integrated Google Drive links for all Class 12 PCM chapters.
* **Smart Summarization:** Uses Generative AI to highlight only the most important exam-oriented points.
* **Graphical UI:** Easy-to-use interface built with **Tkinter**.
* **One-Click Revision:** Converts 30+ pages of NCERT into a single-page mind map.

##  Tech Stack
* **Language:** Python
* **AI Engine:** Google Gemini API
* **GUI Framework:** Tkinter
* **Data Management:** Google Drive API / Links integration
2. Install required libraries:
   ```bash
   pip install google-generativeai
