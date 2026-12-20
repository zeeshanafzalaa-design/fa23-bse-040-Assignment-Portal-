pipeline {
  agent { label 'fa23-bse-040-linux' }   
  triggers { pollSCM('* * * * *') }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
        sh 'echo "Checked out commit: $(git rev-parse HEAD)"'
      }
    }
    stage('Environment Check') {
      steps {
        echo "Job Name: ${env.JOB_NAME}"
        echo "Build Number: ${env.BUILD_NUMBER}"
        echo "Agent Name: ${env.NODE_NAME}"
        sh 'python3 --version'
      }
    }
    stage('Install Dependencies') {
      steps {
        sh 'python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt'
      }
    }
    stage('Test') {
      steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
          sh '. venv/bin/activate && pytest -v --junitxml=test-results.xml'
        }
      }
    }
    stage('Generate Report') {
      steps { sh 'python3 generate_report.py' }
    }
    stage('Archive Artifacts') {
      steps { archiveArtifacts artifacts: 'report.json, test-results.xml', allowEmptyArchive: true }
    }
    stage('Send Report') {
      steps {
        sh 'curl -sS -X POST -H "Content-Type: application/json" -d @report.json http://host.docker.internal:5001/report'
      }
    }
  }
}
