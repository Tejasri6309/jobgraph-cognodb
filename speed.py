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


def create_data():
    with driver.session() as session:

        # Create Skills
        session.run("""
            CREATE (python:Skill {name: $python})
            CREATE (sql:Skill {name: $sql})
            CREATE (javascript:Skill {name: $javascript})
            CREATE (react:Skill {name: $react})
            CREATE (django:Skill {name: $django})
        """,
        python="Python",
        sql="SQL",
        javascript="JavaScript",
        react="React",
        django="Django"
        )

        # Create Companies
        session.run("""
            CREATE (tcs:Company {name: $tcs})
            CREATE (infosys:Company {name: $infosys})
            CREATE (wipro:Company {name: $wipro})
        """,
        tcs="TCS",
        infosys="Infosys",
        wipro="Wipro"
        )

        # Create Jobs
        session.run("""
            CREATE (job1:Job {
                title: $job1,
                location: $location
            })
            CREATE (job2:Job {
                title: $job2,
                location: $location
            })
            CREATE (job3:Job {
                title: $job3,
                location: $location
            })
        """,
        job1="Python Developer",
        job2="React Developer",
        job3="Software Developer",
        location="Hyderabad"
        )

        # Connect Companies to Jobs
        session.run("""
            MATCH (tcs:Company {name: $tcs}),
                  (job1:Job {title: $job1}),
                  (infosys:Company {name: $infosys}),
                  (job2:Job {title: $job2}),
                  (wipro:Company {name: $wipro}),
                  (job3:Job {title: $job3})

            CREATE (tcs)-[:OFFERS]->(job1)
            CREATE (infosys)-[:OFFERS]->(job2)
            CREATE (wipro)-[:OFFERS]->(job3)
        """,
        tcs="TCS",
        job1="Python Developer",
        infosys="Infosys",
        job2="React Developer",
        wipro="Wipro",
        job3="Software Developer"
        )

        # Connect Jobs to Skills
        session.run("""
            MATCH (job1:Job {title: $job1}),
                  (job2:Job {title: $job2}),
                  (job3:Job {title: $job3}),
                  (python:Skill {name: $python}),
                  (sql:Skill {name: $sql}),
                  (javascript:Skill {name: $javascript}),
                  (react:Skill {name: $react}),
                  (django:Skill {name: $django})

            CREATE (job1)-[:REQUIRES]->(python)
            CREATE (job1)-[:REQUIRES]->(sql)
            CREATE (job1)-[:REQUIRES]->(django)

            CREATE (job2)-[:REQUIRES]->(javascript)
            CREATE (job2)-[:REQUIRES]->(react)

            CREATE (job3)-[:REQUIRES]->(python)
            CREATE (job3)-[:REQUIRES]->(javascript)
        """,
        job1="Python Developer",
        job2="React Developer",
        job3="Software Developer",
        python="Python",
        sql="SQL",
        javascript="JavaScript",
        react="React",
        django="Django"
        )

        print("Graph data created successfully!")


try:
    create_data()

except Exception as e:
    print("Error:", e)

finally:
    driver.close()