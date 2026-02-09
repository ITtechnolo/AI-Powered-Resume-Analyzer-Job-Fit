# AI-Powered Resume Analyzer Agent

A standalone Python agent that analyzes resume text and recommends the top 3 job roles with concise 1-line reasoning using Google Gemini AI and LangChain.

## Features
- **AI-Powered Analysis**: Uses Gemini via LangChain for accurate career matching.
- **Robust CLI**: Easy-to-use terminal interface for pasting and analyzing resumes.
- **Free Tier Optimized**: Configured to work seamlessly with the Google Gemini API free tier.
- **Concise Insights**: Provides exactly 3 job roles with a single line of reasoning for each.

## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ITtechnolo/AI-Powered-Resume-Analyzer-Job-Fit.git
   cd AI-Powered-Resume-Analyzer-Job-Fit
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**:
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

4. **Run the Agent**:
   ```bash
   python agent.py
   ```
   Paste your resume text into the terminal and press **Enter twice** to start the analysis.

## Technology Stack
- **Orchestration**: LangChain
- **AI Model**: Google Gemini (via `google-genai` SDK)
- **Environment Management**: `python-dotenv`
