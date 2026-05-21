pipeline {
    agent any

    stages {
        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Dependency Check') {
            steps {
                bat 'python -m pip check'
            }
        }

        stage('Basic Test') {
            steps {
                bat 'python comprehensive_test.py'
            }
        }
    }
}