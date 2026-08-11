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

        session.run("""
            CREATE (candidate:Candidate {
                name: $name
            })
        """, name="Tejasri")

        session.run("""
            MATCH (candidate:Candidate {name: $name}),
                  (python:Skill {name: "Python"}),
                  (sql:Skill {name: "SQL"}),
                  (django:Skill {name: "Django"})

            CREATE (candidate)-[:HAS_SKILL]->(python)
            CREATE (candidate)-[:HAS_SKILL]->(sql)
            CREATE (candidate)-[:HAS_SKILL]->(django)
        """, name="Tejasri")

        print("Candidate created successfully!")

except Exception as e:
    print("Error:", e)

finally:
    driver.close()