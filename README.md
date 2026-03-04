# 📂 Python File Organizer (Automation Tool)

A simple Python automation tool that organizes files in a folder into categorized subfolders such as Images, Documents, Videos, Audio, and Others.

## 🚀 Features

- Automatically detects file types based on extension
- Creates folders if they don’t exist
- Moves files into appropriate categories
- Skips existing folders safely
- Prints real-time logs of file movements
- Displays a summary report at the end

## 📁 Categories Supported

- Images (.jpg, .png, .jpeg)
- Documents (.pdf, .txt, .docx)
- Videos (.mp4, .mkv)
- Audio (.mp3, .wav)
- Others (any unsupported extension)

## 🛠 How to Run

1. Clone the repository
2. Open the project in VS Code
3. Run: python main.py
4. Enter the full path of the folder you want to organize

## 🧠 Example Output

Moved: photo.jpg → Images  
Moved: notes.txt → Documents  
Moved: random.xyz → Others  

Summary:  
Images: 1  
Documents: 1  
Videos: 0  
Audio: 0  
Others: 1  

## 💡 Purpose

This project demonstrates practical file automation using Python, including:

- File handling
- Loop control
- Conditional logic
- Error handling
- Modular project structure

---

Built as part of a journey from learning to building real-world automation tools.