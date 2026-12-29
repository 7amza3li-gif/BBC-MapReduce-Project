Project Description

This project implements a Word Count application using the MapReduce programming model and Python MRJob library.

The system analyzes a BBC text dataset, calculates the frequency of each word, and identifies the Top 100 most frequent words.

Project Objectives

* Process text data using MapReduce.
* Extract words from the input dataset.
* Calculate word frequencies.
* Sort words based on their frequency.
* Generate the Top 100 most frequent words.

MapReduce Implementation

The project consists of two MapReduce steps:

Step 1: Word Counting

* Mapper: Extracts words and converts them to lowercase.
* Reducer: Calculates the total occurrences of each word.

Step 2: Top 100 Ranking

* Mapper: Prepares word-frequency pairs.
* Reducer: Sorts the words and selects the Top 100.

How to Run the Project

Install the required library:

pip install mrjob

Run the project:

python word_count.py chunk_0001.txt

The program generates word-frequency results in JSON format.
