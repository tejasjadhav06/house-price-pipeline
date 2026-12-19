pipeline {
    agent any

    stages {
        stage("Get Code") {
            steps {
                git branch: "main", url: "https://github.com/tejasjadhav06/house-price-pipeline.git"
            }
        }
        stage("Build Docker Image") {
            steps {
                sh "docker build -t tejas0227/house-price-model:${BUILD_NUMBER} ."
            }
        }
        stage('Login to Docker Hub') {
            steps {
                script {
                    withCredentials([usernamePassword(credentialsId: 'docker_cred', passwordVariable: 'DOCKER_PASSWORD', usernameVariable: 'DOCKER_USERNAME')]) {
                        sh "echo ${DOCKER_PASSWORD} | docker login -u ${DOCKER_USERNAME} --password-stdin"
                    }
                }
            }
        }
        stage("Push Image to Docker Hub") {
            steps {
                sh "docker push tejas0227/house-price-model:${BUILD_NUMBER}"
            }
        }
        stage("Update Deployment Image") {
            steps {
                sh "kubectl set image deployment house-price-prediction house-price-model=tejas0227/house-price-model:${BUILD_NUMBER}"
            }
        }
	stage("Check Output") {
    	     steps {
        	sh """
            	kubectl rollout status deployment/house-price-prediction --timeout=120s
            	SELECTOR=\$(kubectl get deployment house-price-prediction -o go-template='{{range \$k, \$v := .spec.selector.matchLabels}}{{\$k}}={{\$v}},{{end}}' | sed 's/,\$//')
            	echo "Selector: \$SELECTOR"
            	POD=\$(kubectl get pods -l "\$SELECTOR" --sort-by=.metadata.creationTimestamp -o jsonpath='{.items[-1].metadata.name}' 2>/dev/null || true)
            	if [ -n "\$POD" ]; then
                	echo "Inspecting pod: \$POD"
                	kubectl logs "\$POD" --tail=50 || true
            	else
                	kubectl logs deployment/house-price-prediction --tail=50 || true
            	fi
        	"""
    	    }
	}


    }
}
