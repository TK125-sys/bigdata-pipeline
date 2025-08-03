def main():
    spark = SparkSession.builder.appName("SampleJob").getOrCreate()
    df = spark.read.csv("data/input.csv", header=True)
    df.show()
    spark.stop()

if __name__ == "__main__":
    main()
