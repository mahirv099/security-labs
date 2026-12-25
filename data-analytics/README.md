# Data analytics for security

Lab work on handling security data at the scale and messiness it actually comes in: processing logs with big-data tools and wrangling tabular data in Python.

## What I did

- **Log processing with Hadoop.** Set up HDFS, loaded connection logs, and ran MapReduce-style jobs (word count and grep) over them to pull patterns out of raw log files rather than reading them line by line.
- **Spark.** Used Spark for distributed processing of the same kind of log data, where the dataset is larger than one machine wants to hold in memory.
- **Data wrangling with pandas.** Joins and anti-joins to line up and compare datasets, for example an anti-join to find records present in one source but missing from another, which is how you spot a host that should be reporting and isn't.

## The point

Security data is big and messy: logs from many hosts, records that don't line up, fields that need cleaning before any analysis. These labs are about the groundwork that has to happen before detection or modelling, getting the data into a shape you can actually ask questions of.

The modelling that builds on this, including an honest look at where a classifier that scored well on paper failed on real traffic, is in my [network attack classifier](https://github.com/mahirv099/network-attack-classifier) repo.

## Skills

Hadoop and HDFS, MapReduce jobs, Spark, and data wrangling with pandas (joins, anti-joins, cleaning).
