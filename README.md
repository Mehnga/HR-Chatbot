# HR Chatbot - My First AI Project

A simple chatbot that answers questions about HR policies from a PDF file.

## Quick Start

```bash
# Step 1: Install packages
pip install -r requirements.txt

# Step 2: Run the chatbot
python chatbot.py
```

That's it! The AI model downloads automatically on first run (~250MB, takes 2-5 minutes).

## What You Need

- Python 3.8 or higher
- Your HR policy PDF file
- Internet connection (for first-time setup only)

## How to Use

1. Make sure your PDF is named `Demo_Company_HR_Policies_Updated.pdf`
2. Put it in the same folder as `chatbot.py`
3. Run: `python chatbot.py`
4. Ask questions like:
   - "What is the vacation policy?"
   - "How many sick days do I get?"
   - "What are the working hours?"
5. Type `quit` to exit

**Note:** First run takes 5-10 minutes (processing PDF + downloading AI model). Next runs are much faster!

## Project Files

```
HR Chatbot/
├── chatbot.py          # The main program (only code file!)
├── requirements.txt    # Python packages to install
├── README.md          # This file
├── Demo_Company_HR_Policies_Updated.pdf  # Your HR document
└── faiss_index/       # Auto-created (stores processed data)
```

## How It Works

1. Loads your PDF document
2. Splits text into small chunks
3. Creates searchable embeddings
4. Uses Google FLAN-T5 AI model to answer questions
5. Finds relevant info and generates answers

## Troubleshooting

**"PDF file not found"**
- Check the PDF is in the same folder as chatbot.py
- Verify filename: `Demo_Company_HR_Policies_Updated.pdf`

**"Module not found"**
- Run: `pip install -r requirements.txt`

**Model download fails**
- Check internet connection
- Need ~500MB free disk space

**Chatbot is slow**
- First run: 5-10 minutes (normal)
- Next runs: Much faster
- AI takes 5-15 seconds per answer (normal for running AI locally)

## Use Your Own PDF

1. Replace the PDF file with yours
2. Open `chatbot.py` in a text editor
3. Find: `pdf_file = "Demo_Company_HR_Policies_Updated.pdf"`
4. Change to your filename
5. Save and run!

## Technical Details

- **AI Model:** Google FLAN-T5 Base (~250MB)
- **Embeddings:** sentence-transformers/all-MiniLM-L6-v2
- **Vector Store:** FAISS
- **Framework:** LangChain + HuggingFace Transformers

## Why This Project is Beginner-Friendly

✅ Only one code file (`chatbot.py`)
✅ No external software needed
✅ AI model downloads automatically
✅ Clear comments explaining each step
✅ Works completely offline after first run
✅ Simple setup (just 2 commands)