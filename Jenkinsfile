pipeline {
    agent any

    stages {

        stage('Check Environment') {
            steps {
                sh 'python3.12 --version'
                sh 'git --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'rm -rf .venv'
                sh 'python3.12 -m venv .venv'
                sh '.venv/bin/python --version'
                sh '.venv/bin/python -m pip install --upgrade pip'
                sh '.venv/bin/python -m pip install -r requirements.txt'
            }
        }

        stage('Validate Application') {
            steps {
                sh '.venv/bin/python -m compileall -q app'
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v --junitxml=test-results.xml'
            }
            post {
                always {
                    junit 'test-results.xml'
                }        
            }
        }
               
        stage('SonarQube Analysis') {
            steps {
                script {
                    steps{
                        withSonarQubeEnv('SonarCloud') {
                        sh """
                            export SONAR_TOKEN="\$SONAR_AUTH_TOKEN"
                            "/opt/sonar-scanner/bin/sonar-scanner"
                        """
                        }        
                    }
                } 
            }
        }                              
    }    
}    

