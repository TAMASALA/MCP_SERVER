import os

from crewai import Agent, Task, Crew
from crewai.tools import tool
import requests

# ============================================
# DISABLE OPENAI - USE ONLY LOCAL OLLAMA
# ============================================
# Remove any OpenAI API key to prevent accidental usage
if "OPENAI_API_KEY" in os.environ:
    del os.environ["OPENAI_API_KEY"]

# Set up local Ollama as the LLM provider
os.environ["OLLAMA_BASE_URL"] = "http://localhost:11434"

# MCP Client: Function to talk to our MCP server

@tool("Student Database Query Tool")
def query_students_mcp(min_marks: int) -> str:
    """Fetches student data from the MCP server where marks > min_marks."""
    url = "http://localhost:5001/query_students"
    payload = {"filter": {"marks": {"gt": min_marks}}}
    response = requests.post(url, json=payload, timeout=15)
    response.raise_for_status()
    results = response.json()
    # Format results into a string for the LLM
    formatted = "\n".join(
        [f"{s['name']} ({s['age']}) scored {s['marks']}" for s in results]
    )
    return formatted

# ============================================
# LOCAL OLLAMA MODELS AVAILABLE
# ============================================
# - granite3-dense:2b          (fast, lightweight)
# - qwen2.5:1.5b               (balanced)
# - deepseek-coder:6.7b        (code-focused)
# - llama3.1:8b                (higher quality)
# - deepseek-r1:latest         (reasoning)

llm_model = os.getenv("LLM_MODEL", "ollama/granite3-dense:2b")

# Set environment variables for litellm to use Ollama
os.environ["OLLAMA_API_BASE"] = "http://localhost:11434"

# Force use of Ollama by using the local provider manager
from crewai import LLM

# Create an explicit LLM configuration for Ollama ONLY
# Using litellm's native Ollama support
local_llm = LLM(
    model="ollama/granite3-dense:2b"
)

# Define the agent with explicit local LLM
student_agent = Agent(
    role="Student Data Assistant",
    goal="Fetch and summarize student data using MCP",
    backstory="You are connected to a student database via MCP",
    verbose=True,
    llm=local_llm,
    allow_delegation=False
)

# Define the task
task = Task(
    description="Show me all students who scored above 80",
    expected_output="A summary of students (name, age, marks) who scored more than 80",
    agent=student_agent,
    tools=[query_students_mcp]
)

# ============================================
# RUN THE CREW WITH LOCAL OLLAMA ONLY
# ============================================
print("=" * 70)
print("🚀 STARTING CREW WITH LOCAL OLLAMA MODEL")
print("=" * 70)
print(f"📋 Using LLM: {llm_model}")
print(f"📍 Ollama URL: http://localhost:11434")
print(f"✅ OpenAI API disabled - using LOCAL model only")
print("=" * 70)
print()

crew = Crew(agents=[student_agent], tasks=[task])
try:
    result = crew.kickoff()
    print("\n" + "=" * 70)
    print("✅ CREW EXECUTION SUCCESSFUL!")
    print("=" * 70)
    print("Final Answer:", result)
except Exception as e:
    print("\n" + "=" * 70)
    print("❌ ERROR DURING CREW EXECUTION")
    print("=" * 70)
    error_msg = str(e)
    
    print(f"\n📌 Error Details:\n{error_msg}\n")
    
    if "ollama" in error_msg.lower() or "connection" in error_msg.lower() or "refused" in error_msg.lower():
        print("\n🔧 TROUBLESHOOTING:")
        print("1. Make sure Ollama is running:")
        print("   $ ollama serve")
        print()
        print("2. Verify the model is available:")
        print("   $ ollama list")
        print()
        print("3. Test Ollama API is working:")
        print("   $ curl http://localhost:11434/api/tags")
        print()
        print("4. If model not found, pull it:")
        print("   $ ollama pull granite3-dense:2b")
        print()
        print("5. Then run this script again:")
        print("   $ python crew.py")
    elif "quota" in error_msg.lower() or "openai" in error_msg.lower():
        print("\n⚠️  OPENAI DETECTED - THIS SHOULD NOT HAPPEN!")
        print("Ensure OPENAI_API_KEY is not set in your environment.")
        print("Run: set OPENAI_API_KEY=")
    else:
        print(f"\n📌 Please check the error above and ensure:")
        print("   - Ollama is running (ollama serve)")
        print("   - Model exists (ollama list)")
        print("   - Port 11434 is accessible")
    
    exit(1)
