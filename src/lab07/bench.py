import random
import timeit
from pathlib import Path

from .sorting import *
from .search import *
from ..lab04.io_text_csv import write_csv

def sort_3(sorts:list) -> list:
    """Берёт все сортировки, поданные на вход и сравнивает их с sorted"""
    sorts = [sorted] + sorts
    # 3 сортировки
    results = {}
    for sort in sorts: results[sort.__name__] = []
    for data_len in range(3):
        data_len = int('1000' + '0' * data_len)
        data = [random.randint(1, data_len) for _ in range(data_len)]
        for sort in sorts:
            t = timeit.timeit(lambda: sort(data), number=1)
            if t > 60:
                results[sort.__name__].append('>60сек')
            else:
                t = timeit.timeit(lambda: sort(data), number=10)
                results[sort.__name__].append(f'{(t / 10):.4f}'[:6])
    sort_name_len = max(max(map(len, results.keys())), 8)
    # print('-' * (sort_name_len + 27))
    # print(*['Имя ф-ии', 'n=10^3', 'n=10^4', 'n=10^5'],sep=' | ')
    # print('-' * (sort_name_len + 27))
    csv_list = []
    for sort_res in results.keys():
        # print(*([sort_res + ' ' * (sort_name_len - len(sort_res))] + results[sort_res]), sep=' | ')
        # print('-' * (sort_name_len + 27))
        csv_list.extend([('sort_3', 10**(n + 3), sort_res, results[sort_res][n]) for n in range(3)])
    return csv_list

def search_line_bin() -> list:
    data = [random.randint(1, 100_000) for _ in range(100_000)]
    res = []
    linear_time = timeit.timeit(lambda: linear_search(data, random.randint(1, 100_000)), number=10_000)
    res.append(('search_line_bin', 10_000, linear_search.__name__, linear_time))
    sort_time = timeit.timeit(lambda: sorted(data), number=1)
    data.sort()
    binary_time = timeit.timeit(lambda: binary_search(data, random.randint(1, 100_000)), number=10_000)
    res.append(('search_line_bin', 10_000, binary_search.__name__, f'{binary_time},{sort_time}'))
    return res

def search_sum_two() -> list:
    res = []
    for i in range(2):
        data = sorted([random.randint(1, 10_000) for _ in range(10 ** (i + 3))])
        for search in [two_sum_fast, two_sum_brute]:
            search_time = timeit.timeit(lambda: search(data, random.randint(1, 100_000)), number=1_000)
            res.append(('search_sum_two', 10 ** (i + 3), search.__name__, search_time))
    return res


def sort_bench() -> None:
    total_res = []
    total_res.extend(sort_3([]))
    total_res.extend(sort_3([bubble_sort, selection_sort, insertion_sort]))
    total_res.extend(search_line_bin())
    total_res.extend(search_sum_two())
    write_csv(total_res, Path(__file__ + '../../../../data/lab07/bench.csv').resolve(), ('task', 'n', 'impl', 'seconds', 'sort_time'))



if __name__ == '__main__':
    random.seed(42)
    sort_bench()

