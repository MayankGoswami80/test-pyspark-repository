from pyspark import  SparkContext

sc =SparkContext(master="local", appName="wordCount")
linesRDD = sc.textFile("word.txt")

wordsRDD = linesRDD.flatMap(lambda line: line.split(" "))
for a in wordsRDD.collect():
    print(a)

wordOccurrenceRDD = wordsRDD.map(lambda word: (word, 1))
for a in wordOccurrenceRDD.collect():
    print(a)

wordCountRDD = wordOccurrenceRDD.reduceByKey(lambda x, y: x + y)
for a in wordCountRDD.collect():
    print(a)

arr = wordCountRDD.collect()
for a in arr:
    print(a)