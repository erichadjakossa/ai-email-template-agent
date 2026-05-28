# ✉️ AI Team Email Agent

AI Team Email Agent is a Streamlit application that generates one collective professional email for a whole team using:

- a Google Docs email template,
- a Google Sheets team/contact list,
- a quote with its reference,
- and OpenAI-powered AI agents.

The application is designed to automate the creation of personalized team emails while keeping a human and professional tone.

---

# 🚀 Features

- Load a Google Docs email template
- Load a Google Sheets team/contact list
- Generate one collective email for the whole team
- Include a quote with its book reference
- Edit the generated subject and body
- Export the final email as CSV
- Clean and intuitive Streamlit interface

---

# 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI API
- Pandas
- Requests

---

# 📂 Project Structure

```text
ai-team-email-agent/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
└── src/
    ├── google_loaders.py
    └── email_agents.py
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ai-team-email-agent.git
cd ai-team-email-agent
```

Create a virtual environment (recommended):

```bash
python -m venv venv
```

Activate it:

## macOS / Linux

```bash
source venv/bin/activate
```

## Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file at the project root:

```text
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📄 Google Docs and Sheets Requirements

Your Google Docs template and Google Sheets file must be shared as:

```text
Anyone with the link can view
```

---

# 📧 How It Works

1. Paste the Google Docs template URL
2. Paste the Google Sheets URL
3. Add a quote, book title, and page
4. Load the template and team data
5. Generate one collective email
6. Edit the generated content if needed
7. Download the final email as CSV

---

# 📊 Example Use Cases

- Team announcements
- Professional outreach
- Educational/community communications
- Event invitations
- Inspirational team emails
- Automated organizational communication

---

# ▶️ Demo link

[app link](https://ai-email-template-agent-eric-adjakossa.streamlit.app/)

---

# 📌 Future Improvements

- Gmail integration
- HTML email export
- Rich email formatting
- Multi-language support
- AI-generated email tone selection
- Template management system
- Agent-based workflow orchestration

---

# 👨‍💻 Author

Eric ADJAKOSSA

Ph.D in Statistics | Data Scientist
- LinkedIn: https://linkedin.com/in/adjakossaerich
- GitHub: https://github.com/erichadjakossa

---

# 📜 License

This project is open-source and available under the MIT License.
