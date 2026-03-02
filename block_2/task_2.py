

class NumberFinder:


    @classmethod
    def find(cls, data: list[int]) -> int:
        experiment_sum = sum(data)
        max_N = max(data)
        X = max_N - experiment_sum + max_N*(max_N-1)/2
        if X ==0:
            X = max_N+1
        return X