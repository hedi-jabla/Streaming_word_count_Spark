from pyspark import SparkContext
from pyspark.streaming import StreamingContext

# Create SparkContext
sc = SparkContext("local[2]", "StreamingWordCount")

# Batch interval = 5 seconds
ssc = StreamingContext(sc, 5)

# Read text stream from socket
lines = ssc.socketTextStream("localhost", 9999)

# Split words
words = lines.flatMap(lambda line: line.split(" "))

# Word count
wordCounts = words.map(lambda w: (w, 1)).reduceByKey(lambda a, b: a + b)

# Print results every batch
wordCounts.pprint()

# Start streaming
ssc.start()
ssc.awaitTermination()
