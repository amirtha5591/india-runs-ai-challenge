import json
import csv

AI_SKILLS = [
    "python","machine learning","deep learning","ai",
    "llm","nlp","tensorflow","pytorch",
    "data science","computer vision","retrieval",
    "ranking","embedding","vector database"
]

results = []

with open("candidates.jsonl","r",encoding="utf-8") as f:
    for line in f:
        c = json.loads(line)

        score = 0

        profile = c.get("profile", {})
        signals = c.get("redrob_signals", {})

        exp = profile.get("years_of_experience", 0)

        if 5 <= exp <= 9:
            score += 30

        skill_names = [
            s.get("name","").lower()
            for s in c.get("skills",[])
        ]

        ai_count = 0

        for skill in skill_names:
            for target in AI_SKILLS:
                if target in skill:
                    score += 5
                    ai_count += 1

        score += signals.get("recruiter_response_rate",0) * 20

        if signals.get("open_to_work_flag",False):
            score += 5

        if signals.get("willing_to_relocate",False):
            score += 5

        results.append({
            "candidate_id": c["candidate_id"],
            "score": round(score,3),
            "reasoning": f"{profile.get('current_title','Candidate')} with {exp} yrs; {ai_count} AI core skills; response rate {signals.get('recruiter_response_rate',0):.2f}."
        })

results.sort(key=lambda x: x["score"], reverse=True)

with open("submission.csv","w",newline="",encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow(["candidate_id","rank","score","reasoning"])

    for rank,row in enumerate(results[:100], start=1):
        writer.writerow([
            row["candidate_id"],
            rank,
            row["score"],
            row["reasoning"]
        ])

print("submission.csv created successfully!")