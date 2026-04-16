import os
from langchain_core.tracers.context import tracing_v2_enabled
from chains.extraction_chain import extraction_chain
from chains.matching_chain import matching_chain
from chains.scoring_chain import scoring_chain
from chains.explanation_chain import explanation_chain
from dotenv import load_dotenv
load_dotenv()  #
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "resume-analyzer1"


def run_pipeline(resume: str, job_description: str, candidate_label: str):
    with tracing_v2_enabled(project_name="resume-analyzer"):

        print(f"\n🔍 Extracting from {candidate_label}...")
        extracted = extraction_chain.invoke({"resume": resume})
        extracted_text = extracted.content
        print(extracted_text)

        print("\n🔗 Matching...")
        matched = matching_chain.invoke({
            "resume_data": extracted_text,
            "job_description": job_description
        })
        matched_text = matched.content
        print(matched_text)

        print("\n📊 Scoring...")
        score = scoring_chain.invoke({"match_data": matched_text})
        score_text = score.content.strip()
        print(score_text)

        print("\n🧠 Explanation...")
        explanation = explanation_chain.invoke({
            "score": score_text,
            "match_data": matched_text
        })
        explanation_text = explanation.content
        print(explanation_text)

        print("\n" + "="*50)
        return {
            "candidate": candidate_label,
            "score": score_text,
            "explanation": explanation_text
        }


if __name__ == "__main__":

    job_description = """
    Looking for a Data Scientist with:
    - Python
    - Machine Learning
    - Deep Learning
    - SQL
    - NLP
    """

    strong_resume = """
    Data Scientist with 5 years experience.
    Skills: Python, Machine Learning, Deep Learning, NLP, SQL
    Tools: TensorFlow, PyTorch
    """

    average_resume = """
    Data Analyst with 2 years experience.
    Skills: Python, SQL, Excel
    """

    weak_resume = """
    Fresher with basic knowledge of Excel and Word.
    """

    results = []

    print("===== STRONG CANDIDATE =====")
    results.append(run_pipeline(strong_resume, job_description, "Strong"))

    print("\n===== AVERAGE CANDIDATE =====")
    results.append(run_pipeline(average_resume, job_description, "Average"))

    print("\n===== WEAK CANDIDATE =====")
    results.append(run_pipeline(weak_resume, job_description, "Weak"))

    print("\n\n========== FINAL SUMMARY ==========")
    for r in results:
        print(
            f"{r['candidate']:10} | Score: {r['score']:>3} | {r['explanation'].splitlines()[-1]}")
