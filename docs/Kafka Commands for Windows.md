
1. Start Zookeeper in Terminal:

YOUR-KAFKA-PATH\bin\windows\zookeeper-server-start.bat YOUR-KAFKA-PATH\config\zookeeper.properties

FOR EXAMPLE: MY KAFKA PATH IS C:\KAFKA. SO THE COMMAND WOULD BE:

C:\kafka\bin\windows\zookeeper-server-start.bat C:\kafka\config\zookeeper.properties


2. Start Kafka Server in Terminal:

YOUR-KAFKA-PATH\kafka-server-start.bat YOUR-KAFKA-PATH\config\server.properties

FOR EXAMPLE: MY KAFKA PATH IS C:\KAFKA. SO THE COMMAND WOULD BE:

C:\kafka\kafka-server-start.bat C:\kafka\config\server.properties


3. Create a new topic called transactions:

kafka-topics.bat --bootstrap-server localhost:9092 --topic transactions --create --partitions 3 --replication-factor 1

4. Check that the topic was created:

kafka-topics.bat --bootstrap-server localhost:9092 --list

