# Docker Demo: Flask + Redis visit counter

A small web app used to teach Docker end to end. It shows: image, container,
Dockerfile, port mapping, logs, exec, resource limits, networking by name,
volumes, Compose, Docker Hub and Jenkins.

Open the app and you see a page with the container ID and a visit counter.

## Files
| File | Purpose |
|---|---|
| app/app.py | The web app (Flask) |
| app/requirements.txt | Python libraries |
| app/Dockerfile | Recipe to build the image |
| docker-compose.yml | Runs web + redis together |
| Jenkinsfile | CI/CD: build and push the image |

## Get the code
```
git clone https://github.com/YOURNAME/docker-demo.git
cd docker-demo
```

## Demo 1: Build and run one container (Dockerfile)
```
docker build -t demo-app:1.0 ./app
docker images
docker run -d --name web -p 5000:5000 demo-app:1.0
docker ps
curl localhost:5000
```
Say: "The image is the recipe, the container is the dish. -p 5000:5000 opens the delivery window."
Refresh the page: the counter goes up, but it is stored in memory only.

## Demo 2: Look inside a running container
```
docker logs web
docker top web
docker exec -it web bash
ls
exit
docker stats --no-stream
```
Say: "top shows the processes inside. It is just a normal Linux process with walls around it."

## Demo 3: Lifecycle and the memory problem
```
docker stop web
docker start web
curl localhost:5000
docker rm -f web
```
After the restart the counter goes back to 1. Say: "Container data is temporary."

## Demo 4: Limit memory and CPU
```
docker run -d --name limited --memory=256m --cpus=0.5 -p 5001:5000 demo-app:1.0
docker stats --no-stream
docker rm -f limited
```

## Demo 5: Compose (web + redis) and volumes
```
docker compose up -d --build
docker compose ps
curl localhost:5000
curl localhost:5000
```
The counter is now stored in Redis. The web container found Redis by its name (redis).
Prove the volume works:
```
docker compose down
docker compose up -d
curl localhost:5000
```
The count continues, because the volume redis-data kept it. Then:
```
docker volume ls
docker network ls
docker compose logs -f web
```
(Press Ctrl+C to stop following logs.)

## Demo 6: Push to Docker Hub
```
docker login
docker tag demo-app:1.0 YOURNAME/demo-app:1.0
docker push YOURNAME/demo-app:1.0
```
Anyone can now run it: `docker run -d -p 5000:5000 YOURNAME/demo-app:1.0`

## Demo 7: Jenkins
Create a Pipeline job from this repo. It uses the Jenkinsfile and a Jenkins
credential with ID `dockerhub`. Replace YOURNAME in the Jenkinsfile first.

## Clean up
```
docker compose down -v
docker system prune -f
```

## Fixes
| Problem | Run |
|---|---|
| Cannot connect to the Docker daemon | sudo service docker start |
| permission denied | sudo usermod -aG docker $USER && newgrp docker |
| port is already allocated | docker ps -a, then docker rm -f NAME |
| container name is already in use | docker rm -f NAME |
