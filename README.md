🤖 AI-Powered Resume Screening System
An intelligent resume screening pipeline built with LangChain, LangSmith, and Groq (LLaMA 3.3) that automatically extracts, matches, scores, and explains candidate-job fit.

📌 Overview
This system automates resume screening by running each resume through a 4-stage AI pipeline:

Extraction — Parses skills, tools, and experience from the resume
Matching — Compares resume against job description
Scoring — Assigns a fit score from 0–100
Explanation — Generates strengths, weaknesses, and a hiring recommendation

All pipeline runs are traced and monitored via LangSmith.

🗂️ Project Structure
resume_analyzer/
│
├── main.py
├── .env
│
├── chains/
│   ├── __init__.py
│   ├── llm.py
│   ├── extraction_chain.py
│   ├── matching_chain.py
│   ├── scoring_chain.py
│   └── explanation_chain.py
│
└── prompts/
    ├── __init__.py
    ├── extraction_prompt.py
    ├── matching_prompt.py
    ├── scoring_prompt.py
    └── explanation_prompt.py

⚙️ Setup & Installation
1. Clone the repository
bashgit clone https://github.com/your-username/resume-analyzer.git
cd resume-analyzer
2. Create a virtual environment
bashpython3 -m venv .venv
source .venv/bin/activate  # Mac/Linux
.venv\Scripts\activate     # Windows
3. Install dependencies
bashpip install langchain langchain-core langchain-groq langsmith groq python-dotenv
4. Get your free API keys
ServiceLinkCostGroq APIconsole.groq.comFreeLangSmithsmith.langchain.comFree tier
5. Create a .env file in the project root
GROQ_API_KEY=your-groq-key-here
LANGCHAIN_API_KEY=your-langsmith-key-here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=resume-analyzer
6. Run the pipeline
bashpython3 main.py

🧠 How It Works
Resume + Job Description
        │
        ▼
 ┌─────────────┐
 │  Extraction  │  → Skills, Tools, Experience
 └─────────────┘
        │
        ▼
 ┌─────────────┐
 │   Matching   │  → Matching Skills, Missing Skills, Match %
 └─────────────┘
        │
        ▼
 ┌─────────────┐
 │   Scoring    │  → Score (0–100)
 └─────────────┘
        │
        ▼
 ┌─────────────┐
 │ Explanation  │  → Strengths, Weaknesses, Recommendation
 └─────────────┘
Each stage is a separate LangChain chain (prompt | llm) making the system modular and easy to extend.

📊 Sample Output
===== STRONG CANDIDATE =====
🔍 Extracting...
Skills: Python, Machine Learning, Deep Learning, NLP, SQL
Tools: TensorFlow, PyTorch
Experience: 5 years

📊 Scoring...
100

🧠 Explanation...
Strengths: Perfect skill match with all required technologies.
Weaknesses: No notable weaknesses identified.
Recommendation: Strong Hire

===== WEAK CANDIDATE =====
📊 Scoring...
0
Recommendation: Reject

🔍 LangSmith Tracing
Every pipeline run is automatically traced in LangSmith. This enables:

Viewing inputs/outputs at each chain step
Debugging failed or unexpected responses
Monitoring latency and token usage

To view traces: go to smith.langchain.com → project resume-analyzer

🛠️ Tech Stack
ToolPurposeLangChainPipeline orchestrationLangSmithTracing & monitoringGroq (LLaMA 3.3 70B)LLM inference (free)Python 3.10+Core languagepython-dotenvEnvironment management
