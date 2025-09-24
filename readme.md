Steps
1. Build the Docker image
docker build -t timestamp-writer:1.1 .

2. Create a Docker volume
docker volume create my_data

3. Run the container with the volume mounted
docker run -d --name writer_persistent -v my_data:/data timestamp-writer:1.1

4. Check logs
docker logs -f writer_persistent
# Press Ctrl+C to stop following logs

5. Verify data inside the volume
docker exec writer_persistent cat /data/log.txt

6. Stop and remove the container
docker stop writer_persistent
docker rm writer_persistent

7. Start a new container using the same volume
docker run -d --name writer_persistent2 -v my_data:/data timestamp-writer:1.1
sleep 2
docker exec writer_persistent2 cat /data/log.txt
# You should see all previous timestamps plus new ones being appended.

### Notes
- The volume `my_data` preserves data even if containers are deleted.
- To completely remove data, delete the volume:
docker volume rm my_data