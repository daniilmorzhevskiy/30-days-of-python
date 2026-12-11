# Описательная статистика стандартной библиотекой (без зависимостей).
# statistics -> https://docs.python.org/3/library/statistics.html
import statistics

def summary(data):
    return {
        "mean": round(statistics.mean(data), 4),
        "median": round(statistics.median(data), 4),
        "pstdev": round(statistics.pstdev(data), 4),
    }
