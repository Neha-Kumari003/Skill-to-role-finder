import json
from flask import Flask, render_template, request

app = Flask(__name__)
with open("roles.json", encoding="utf-8") as f:
    ROLES = json.load(f)

ALIASES = {"ms excel": "excel", "advanced excel": "excel", "js": "javascript",
           "powerbi": "power bi", "html5": "html", "css3": "css",
           "mysql": "sql", "postgresql": "sql", "github": "git"}
FIELDS = ["name", "email", "phone", "city", "links", "degree", "skills",
          "experience", "projects"]

def parse_skills(text):
    found = {}
    for raw in text.replace("\n", ",").split(","):
        skill = raw.strip()
        if skill:
            key = skill.lower()
            found[ALIASES.get(key, key)] = skill
    return found

def match_roles(skills):
    results = []
    for title, role in ROLES.items():
        core, extra = role["core"], role["extra"]
        have = [s for s in core + extra if s.lower() in skills]
        points = sum(2 if s in core else 1 for s in have)
        total = 2 * len(core) + len(extra)
        results.append({
            "title": title,
            "score": round(100 * points / total),
            "have": have,
            # core skills come first, so they are learnt first
            "missing": [s for s in core + extra if s.lower() not in skills],
        })
    return sorted(results, key=lambda r: r["score"], reverse=True)

@app.get("/")
def home():
    return render_template("index.html", roles=ROLES, aliases=ALIASES)

@app.post("/result")
def result():
    data = {k: request.form.get(k, "").strip()[:3000] for k in FIELDS}
    skills = parse_skills(data["skills"])
    matches = match_roles(skills)[:3]
    chosen = request.form.get("role")
    if chosen not in ROLES:
        chosen = matches[0]["title"]
    # put skills that matter for the chosen role first
    wanted = [s.lower() for s in ROLES[chosen]["core"] + ROLES[chosen]["extra"]]
    ordered = [skills[k] for k in sorted(skills, key=lambda k: k not in wanted)]
    lines = lambda t: [x.strip() for x in t.splitlines() if x.strip()]
    return render_template("result.html", d=data, matches=matches, role=chosen,
                           skills=ordered, experience=lines(data["experience"]),
                           projects=lines(data["projects"]))

if __name__ == "__main__":
    app.run(debug=True)
