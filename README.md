# bigdata-kafka-demo
### Final Configuration That Worked

After trying multiple Kafka Docker images, the Wurstmeister distribution proved most reliable:

```yaml
# docker-compose.yml
version: '3'
services:
  zookeeper:
    image: wurstmeister/zookeeper:latest
    ports: ["2181:2181"]

  kafka:
    image: wurstmeister/kafka:2.13-2.8.1
    ports: ["9092:9092"]
    environment:
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://127.0.0.1:9092
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_CREATE_TOPICS: "test-topic:1:1"

## Screenshots

### 1. Docker Containers Running
![Docker Containers](screenshots/docker-ps.png)
*Capture de la commande `docker ps` montrant Kafka et Zookeeper en cours d'exécution*

### 2. Producer Sending Messages
![Producer Output](screenshots/producer.png)
*Le producteur envoyant 10 messages à Kafka*

### 3. Consumer Receiving Messages  
![Consumer Output](screenshots/consumer.png)
*Le consommateur recevant les messages en temps réel*
##  **Status: WORKING!** 
The project is fully functional. Kafka is running successfully with a working producer-consumer example.

**Proof of Execution:**
-  Docker containers are running
-  Producer sends messages successfully  
-  Consumer receives messages in real-time
-  All components communicate correctly
### 4. Kafka Startup Logs
![Kafka Logs](screenshots/kafka-logs.png)
*Les logs de démarrage de Kafka montrant un démarrage réussi*
