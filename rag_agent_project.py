import os
#  Is sahi line ko likhein:
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Load Environment Variables from .env file Safely
load_dotenv()

# Check agar API Key load hui hai ya nahi
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("❌ ERROR: GEMINI_API_KEY not found in .env file. Please check Step 1.")

# 2. Initialize Patched Gemini Engine using Protected Environment Variable
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=os.getenv("GEMINI_API_KEY")
)

# 3. Core RAG Component: Local File Reader
def read_local_knowledge_base():
    file_path = './knowledge_base/company_info.txt'
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    else:
        return "Knowledge base file not found."

if __name__ == "__main__":
    print("环境 Loaded: Processing Document Retrieval (RAG Workflow)...")
    
    context_data = read_local_knowledge_base()
    
    rag_prompt = f"""
    You are an expert technical intelligence agent. Below is the internal documentation retrieved from our local knowledge base:
    
    ---
    {context_data}
    ---
    
    Based ONLY on the provided context above, generate a highly structured, beautiful internal intelligence markdown report.
    Highlight the Tech Stack, Refund Rules, and the recent June 2026 Database Bug with its solution.
    """
    
    print("✍️ Synthesizing Final Report using Secure Google Gemini 2.5 Engine...")
    
    try:
        ai_response = llm.invoke(rag_prompt)
        
        output_file_path = "rag_internal_report.md"
        with open(output_file_path, "w", encoding="utf-8") as out_file:
            out_file.write(ai_response.content)
            
        print(f"\n✅ Success! Final report saved securely to '{output_file_path}'")
        
    except Exception as e:
        print(f"\n❌ Execution Error: {str(e)}")