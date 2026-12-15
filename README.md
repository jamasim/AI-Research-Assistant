
# AI Research Assistant Agent

An AI-powered research assistant that generates structured research reports from user-provided topics using Google's Gemini AI.

## 1. Project Overview

The AI Research Assistant Agent is designed to help students and researchers generate organized research reports quickly. Users enter a topic, and the system uses a Generative AI model to produce informative content in a structured format.

The project includes a command-line interface for local use and a Telegram bot interface for remote interaction when Telegram API connectivity is available.

## 2. Main Features

- AI-powered research report generation.
- Structured reports with seven sections.
- Simple English output.
- Automatic TXT report generation.
- Automatic report storage.
- Temporary API error handling and retry mechanism.
- Interactive command-line interface.
- Telegram bot integration.
- Secure API key management using environment variables.

## 3. Report Structure

Every generated report contains:

1. Research Title
2. Introduction
3. Background
4. Key Findings
5. Important Concepts
6. Conclusion
7. Further Research Questions

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini AI | Research content generation |
| python-telegram-bot | Telegram bot integration |
| python-dotenv | Environment variable management |
| VS Code | Development environment |

## 5. Project Structure

```text
AI_Research_Assistant/
│
├── venv/
├── research_reports/
├── .env
├── .gitignore
├── requirements.txt
├── research_agent.py
├── main.py
├── local_demo.py
└── README.md
```

## 6. Installation

### Step 1: Clone or download the project

Open the project folder in Visual Studio Code.

### Step 2: Create virtual environment

```bash
python -m venv venv
```

### Step 3: Activate virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

Never share API keys or upload the `.env` file publicly.

## 7. Running the Application

### Local Research Assistant

```bash
python local_demo.py
```

Enter a research topic to generate a report.

Type `exit` to close the application.

Generated reports are stored in the `research_reports` directory.

### Telegram Bot

```bash
python main.py
```

The Telegram bot can receive research topics and return generated reports when the Telegram API is reachable.

## 8. System Workflow

1. User enters a research topic.
2. Application validates the input.
3. Research topic is sent to Gemini AI.
4. Gemini generates structured research content.
5. Application displays the generated report.
6. Report is saved as a TXT file in the reports directory.

## 9. Error Handling

The application includes:
- Missing API key validation.
- Empty topic validation.
- Automatic retries for temporary AI service errors.
- Error messages when report generation fails.

## 10. Limitations

- Generated content should be independently verified.
- The current implementation does not perform live web searches.
- It does not automatically provide verified academic citations.
- Telegram operation depends on connectivity to the Telegram API.
- AI-generated information may occasionally be inaccurate.

## 11. Future Enhancements

- Live web search and source citations.
- PDF report generation.
- Research history and database integration.
- Improved Telegram commands.
- User authentication and report management.
- Research export in multiple formats.

## 12. Conclusion

The AI Research Assistant Agent demonstrates how Generative AI can be integrated into a practical application to assist with research and information organization. It combines Python, Gemini AI, and Telegram bot integration into a modular system with automatic report generation and storage.
