from mrjob.job import MRJob
from mrjob.step import MRStep
import re


class WordCount(MRJob):

    # STEP 1: Mapper - Extract words
    def mapper_get_words(self, _, line):
        words = re.findall(r'\b[a-zA-Z]+\b', line.lower())

        for word in words:
            yield word, 1

    # STEP 1: Reducer - Count occurrences
    def reducer_count_words(self, word, counts):
        yield word, sum(counts)

    # STEP 2: Mapper - Prepare words for ranking
    def mapper_prepare_ranking(self, word, count):
        yield None, (count, word)

    # STEP 2: Reducer - Select Top 100
    def reducer_top_100(self, _, pairs):

        top_words = sorted(
            pairs,
            key=lambda item: (-item[0], item[1])
        )[:100]

        for rank, (count, word) in enumerate(
            top_words, start=1
        ):
            yield f"{rank:03d}", {
                "word": word,
                "count": count
            }

    # Define MapReduce steps
    def steps(self):
        return [
            MRStep(
                mapper=self.mapper_get_words,
                reducer=self.reducer_count_words
            ),
            MRStep(
                mapper=self.mapper_prepare_ranking,
                reducer=self.reducer_top_100
            )
        ]


if __name__ == '__main__':
    WordCount.run()