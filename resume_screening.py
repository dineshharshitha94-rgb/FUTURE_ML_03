import pandas as pd
data = pd.read_csv("resumes.csv")

job_skills = ["Python", "Machine Learning"]

print("Job Skills Required:", job_skills)

scores = []
for skills in data["Skills"]:
    skill_list = [s.strip() for s in skills.split(",")]
    score = 0
    for skill in job_skills:
        if skill in skill_list:
            score += 1 
    scores.append(score)
data["Score"] = scores
data = data.sort_values(by="Score", ascending=False)
print("\nCandidate Ranking:")
print(data[["Name", "Score"]])