import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

try:
    with driver.session() as session:

        result = session.run("""
            MATCH (candidate:Candidate {name: $candidate_name})
                  -[:HAS_SKILL]->(skill:Skill)
                  <-[:REQUIRES]-(job:Job)
                  <-[:OFFERS]-(company:Company)

            RETURN DISTINCT
                company.name AS company,
                job.title AS job,
                collect(skill.name) AS matching_skills
            ORDER BY company, job
        """, candidate_name="Tejasri")

        print("\nRecommended Jobs")
        print("-------------------------")

        for record in result:
            print(
                f"Company: {record['company']}"
            )
            print(
                f"Job: {record['job']}"
            )
            print(
                f"Matching Skills: {', '.join(record['matching_skills'])}"
            )
            print("-------------------------")

except Exception as e:
    print("Error:", e)

finally:
    driver.close()