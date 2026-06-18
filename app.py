import json
from datetime import datetime


class ResumeAnalyzer:

    def __init__(self):
        with open("skills.json", "r") as file:
            self.skills = json.load(file)["skills"]

    def get_resume(self):
        print("\nPaste your resume.")
        print("Type END on a new line when finished.\n")

        lines = []

        while True:
            line = input()

            if line.upper() == "END":
                break

            lines.append(line)

        return " ".join(lines)

    def analyze(self, resume):

        found_skills = []
        missing_skills = []

        for skill in self.skills:
            if skill.lower() in resume.lower():
                found_skills.append(skill)
            else:
                missing_skills.append(skill)

        score = int((len(found_skills) / len(self.skills)) * 100)

        return score, found_skills, missing_skills

    def recommend_roles(self, skills):

        roles = []

        if "Python" in skills:
            roles.append("Python Developer")

        if "SQL" in skills:
            roles.append("Data Analyst")

        if "Machine Learning" in skills:
            roles.append("Machine Learning Engineer")

        if "Java" in skills:
            roles.append("Backend Developer")

        if "HTML" in skills and "CSS" in skills:
            roles.append("Frontend Developer")

        if not roles:
            roles.append("General Software Developer")

        return roles

    def experience_level(self, score):

        if score >= 80:
            return "Advanced"

        elif score >= 50:
            return "Intermediate"

        return "Beginner"

    def save_report(self, report):

        with open("analysis_report.txt", "w") as file:
            file.write(report)

    def run(self):

        resume = self.get_resume()

        score, found, missing = self.analyze(resume)

        roles = self.recommend_roles(found)

        level = self.experience_level(score)

        report = f"""
=============================
AI RESUME ANALYSIS REPORT
=============================

Resume Score: {score}/100

Experience Level: {level}

Skills Found:
{chr(10).join(found)}

Missing Skills:
{chr(10).join(missing[:5])}

Recommended Roles:
{chr(10).join(roles)}

Suggestions:
"""

        if "Git" not in found:
            report += "\n- Learn Git & GitHub"

        if "Docker" not in found:
            report += "\n- Learn Docker"

        if "AWS" not in found:
            report += "\n- Learn AWS"

        if "Machine Learning" not in found:
            report += "\n- Learn Machine Learning"

        print(report)

        self.save_report(report)

        print("\nReport saved as analysis_report.txt")


analyzer = ResumeAnalyzer()
analyzer.run()
