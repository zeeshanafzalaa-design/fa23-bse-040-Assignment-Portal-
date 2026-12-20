# CSC418 DevOps Assignment 3 - Assignment Submission Portal (Jenkins CI)

Flask portal that accepts student name, registration number, assignment title and
submission URL, validates them, saves valid submissions and lists them.
CI runs on a Jenkins Controller/Agent setup in Docker.

## Files
- `app.py` - portal; `templates/index.html` - page
- `tests/test_app.py` - 3 automated tests
- `receiver.py` - local report receiver (port 5001, run on host, outside Docker)
- `generate_report.py` - builds `report.json` from pytest results
- `Jenkinsfile` - pipeline (runs on the Jenkins agent)

## Run locally
    python -m venv venv
    # Windows: .\venv\Scripts\Activate.ps1   |  Linux: source venv/bin/activate
    pip install -r requirements.txt
    python app.py          # http://localhost:5000
    pytest -v              # run tests
    python receiver.py     # report receiver on 0.0.0.0:5001

## Jenkins setup (replace <reg> with your lowercase registration number)
    docker network create fa23-bse-040-jenkins-network
    docker volume create fa23-bse-040-jenkins-home
    docker volume create fa23-bse-040-agent-workspace
    docker run -d --name fa23-bse-040-jenkins-controller --network fa23-bse-040-jenkins-network --cpus="1.5" --memory="2g" -p 8081:8080 -p 50000:50000 -v fa23-bse-040-jenkins-home:/var/jenkins_home jenkins/jenkins:lts
1. Open http://localhost:8081, unlock, install suggested plugins.
2. Built-in node: executors = 0.
3. New node `fa23-bse-040-linux` (permanent, 1 executor, root `/home/jenkins/agent`, label `fa23-bse-040-linux`, inbound/WebSocket).
4. Start the agent with the node secret:

        docker run -d --name fa23-bse-040-jenkins-agent --network <reg>-jenkins-network --cpus="1.0" --memory="1g" --add-host host.docker.internal:host-gateway -v <reg>-agent-workspace:/home/jenkins/agent jenkins/inbound-agent:latest -url http://fa23-bse-040-jenkins-controller:8080 -secret <SECRET> -name "fa23-bse-040-linux" -workDir "/home/jenkins/agent"
        docker exec -u 0 fa23-bse-040-jenkins-agent bash -c "apt-get update && apt-get install -y python3 python3-pip python3-venv curl"
5. Create Pipeline job `fa23-bse-040-assignment-pipeline`: Pipeline script from SCM, Git, your repo, `Jenkinsfile`. Start `receiver.py` first, then Build Now.
