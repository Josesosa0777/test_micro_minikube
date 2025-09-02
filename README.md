Crear virtual environment:
uv venv
o bien:
python3 -m venv .venv
. .venv/bin/activate

Instalar librerias:
pip install -r requirements.txt

Instalar Minikube y kubectl
Minikube: cluster Kubernetes local

brew install minikube  
brew install kubectl

minikube version
kubectl version --client

Be sure you have docker installed, and open it
docker --version


Iniciar el cluster local
```
minikube start # o bien: minikube start --driver=docker
```

Nota: Si quieres asegurarte de empezar limpio, puedes reiniciar Minikube completamente:
```
minikube delete
minikube start --driver=docker
```

Construir la imagen Docker usando Minikube
```
eval $(minikube docker-env)   # apunta Docker local a Minikube
```

Verifica que Docker esté apuntando a Minikube:
```
docker info | grep "Name" 
```
Debería mostrar algo como: Name: minikube

```
docker build -t banking-microservice:latest .
docker images # Verifica que la imagen exista
```

Desplegar postgres
```
kubectl apply -f postgres-deployment.yaml  # si se creó postgres deployment
kubectl apply -f postgres-service.yaml  # si creaste el Service
```

Desplegar el microservicio
```
kubectl apply -f k8s-deployment.yaml
kubectl apply -f k8s-service.yaml
```

verifica pods:
```
kubectl get pods
kubectl get svc
```

Acceder a la API
Obtener URL del servicio:
```
minikube service banking-service --url
```

