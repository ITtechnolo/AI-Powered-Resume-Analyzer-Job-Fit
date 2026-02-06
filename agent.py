from google import genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def analyze_resume(resume_text):
    """
    Analyzes resume text using the direct google-genai SDK.
    Avoids LangChain 404 errors.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "Error: GOOGLE_API_KEY not found in .env file."

    # A list of high-demand job roles
    job_roles = [
        "Data Scientist", "Software Engineer", "Machine Learning Engineer",
        "Business Analyst", "Data Analyst", "Product Manager",
        "DevOps Engineer", "Frontend Developer", "Backend Developer",
        "Full Stack Developer", "Cloud Architect", "UI/UX Designer",
        "Cybersecurity Analyst", "Quality Assurance Engineer", "Project Manager"
    ]

    try:
        # Using the direct google-genai package
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
        You are an AI Resume Analyzer. 
        Analyze the following resume and select the top 3 most suitable job roles from this list:
        {", ".join(job_roles)}
        
        For EACH of the top 3 roles, provide a concise 1-line reasoning based on specific skills found in the resume.
        
        Format the output EXACTLY like this (don't add any other text):
        1. [Role Name] - [1-line reasoning]
        2. [Role Name] - [1-line reasoning]
        3. [Role Name] - [1-line reasoning]
        
        Resume: {resume_text}
        """
        
        response = client.models.generate_content(
            model='gemini-flash-latest',
            contents=prompt
        )
        
        if response.text:
            return response.text.strip()
        else:
            return "The AI was able to analyze the resume but didn't return any specific roles. Try adding more details to the resume text."
            
    except Exception as e:
        return f"An error occurred: {str(e)}"

if __name__ == "__main__":
    print("\n--- AI Resume Analyzer (Direct Gemini Agent) ---")
    print("Paste your resume text below. Press Enter twice (empty line) to finish:\n")
    
    # Allow multiline input
    lines = []
    while True:
        try:
            line = input()
            if line == "":
                break
            lines.append(line)
        except EOFError:
            break
    
    user_resume = "\n".join(lines)
    
    if user_resume.strip():
        print("\nAnalyzing...\n")
        result = analyze_resume(user_resume)
        print(result)
    else:
        print("No resume text provided.")
