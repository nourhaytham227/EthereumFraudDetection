export KAFKA_HOME=/opt/kafka

1. Start Zookeeper:

"$KAFKA_HOME/bin/zookeeper-server-start.sh" "$KAFKA_HOME/config/zookeeper.properties"

2. Start kafka server
"$KAFKA_HOME/bin/kafka-server-start.sh" "$KAFKA_HOME/config/server.properties"

3. Create topic called transaction
"$KAFKA_HOME/bin/kafka-topics.sh" --bootstrap-server localhost:9092 \
  --topic transactions --create --partitions 3 --replication-factor 1

4. Check that topic was created
"$KAFKA_HOME/bin/kafka-topics.sh" --bootstrap-server localhost:9092 --list
