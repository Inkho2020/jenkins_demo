pipeline {
    agent any
    environment {
        IMAGE="docker.io/wohus/wohus-fastapi"
        TAG="$BUILD_NUMBER"

    }
    stages {
        stage ('checkout') {
            steps {
                sh 'echo "Checking out from privet repo"'
                git branch: 'main', credentialsId: 'admin', poll: false,
                url: 'https://github.com/Inkho2020/wohus-fastapi.git'
            }
        }
        stage ('build') {
            steps {
                sh 'echo "Build app container"'
                sh 'docker build -t "$IMAGE:$TAG" -t "$IMAGE:latest" .'
            }
        }
        stage ('push') {
            steps {
                withCredentials([usernamePassword(credentialsId:
                'dockerhub', passwordVariable: 'DOCKERHUB_PWD',
                usernameVariable: 'DOCKERHUB_USER')]) {
                sh 'echo "Push build to dockerhub"'
                sh 'echo "Login to Docker hub"'
                sh 'echo "$DOCKERHUB_PWD" | docker login -u
                "$DOCKERHUB_USER" --password-stdin'
                sh 'docker push "$IMAGE:$TAG"'
                sh 'docker push "$IMAGE:latest"'
}
            }
        }
        stage ('deploy') {
            steps {
                sh 'echo "Deploy app on E2C or docker container"'
                sh 'docker pull "$IMAGE:$TAG"'
                sh 'docker rm -f wohus-fastapi || true'
                sh 'docker run -d --name wohus-fastapi -p 18000:8000 "$IMAGE:$TAG"'
            }
        }
        stage ('test') {
            steps {
                sh 'echo "Run and test app"'
                sh 'sleep 2; echo "Open http://localhost:18000 to check app"'
            }
        }
    }
}