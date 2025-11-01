## Build  application:
<code> docker build -t myapp1:latest . </code>

## Push the image to a container registry
#### Log in to Docker Hub
docker login

#### Tag the image for the registry
docker tag myapp1:latest <your-dockerhub-username>/myapp1:latest

#### Push the image
docker push <your-dockerhub-username>/myapp1:latest

#### Deploy the container locally
docker run -d -p 7860:7860 --name demo1 <your-dockerhub-username>/myapp1:latest

#### Check the container status
docker ps // Shows running containers.

docker logs demo1 // Shows logs from your container.

docker inspect demo1 // Shows detailed info about resources and networking.

## Code updates:
docker build -t myapp1:latest .

#### Remove old image:
docker stop demo1
docker rm demo1

#### Run new container
docker run -d -p 7860:7860 --name demo1 <your-dockerhub-username>/myapp1:latest

