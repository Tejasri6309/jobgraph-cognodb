import os

from flask import Flask, render_template, request
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

app = Flask(__name__)

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


@app.route("/", methods=["GET", "POST"])
def home():

    jobs = []
    candidate_name = ""
    error = ""

    if request.method == "POST":

        candidate_name = request.form.get("candidate_name", "").strip()

        if not candidate_name:
            error = "Please enter a candidate name."

        else:
            try:
                with driver.session() as session:

                    result = session.run("""
                        MATCH (candidate:Candidate)
                              -[:HAS_SKILL]->(skill:Skill)
                              <-[:REQUIRES]-(job:Job)
                              <-[:OFFERS]-(company:Company)

                        WHERE toLower(candidate.name) = toLower($candidate_name)

                        RETURN DISTINCT
                            company.name AS company,
                            job.title AS job,
                            collect(skill.name) AS matching_skills

                        ORDER BY company, job
                    """, candidate_name=candidate_name)

                    jobs = result.data()

            except Exception as e:
                print("Database error:", e)
                error = "Unable to connect to the database. Please try again."

    return render_template(
        "index.html",
        jobs=jobs,
        candidate_name=candidate_name,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)