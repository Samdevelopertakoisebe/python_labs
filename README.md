# Самбуров Георгий

# Лабораторная работа 1
## 1

![Тестовые данные](./images/lab01/img.png)

## 2

![Тестовые данные](./images/lab01/img_2.png)

## 3

![Тестовые данные](./images/lab01/img_5.png)

## 4

![Тестовые данные](./images/lab01/img_6.png)

## 5

![Тестовые данные](./images/lab01/img_8.png)

## 6

![Тестовые данные](./images/lab01/img_4.png)

## 7

![Тестовые данные](./images/lab01/img_12.png)

# Лабораторная работа 2
## 1

### min_max
![Принты](./images/lab02/img.png)
![Выводы](./images/lab02/img_1.png)
```python
def min_max(nums):
    maxx, minn = -2**63, 2**63
    if len(nums) == 0:
        raise ValueError
    for x in nums:
        if x > maxx:
            maxx = x
        if x < minn:
            minn = x
    return maxx, minn
```

### unique_sorted
![Принты](./images/lab02/img_2.png)
![Выводы](./images/lab02/img_3.png)
```python
def unique_sorted(nums):
    nums = list(set(nums))
    changed = True
    while changed:
        changed = False
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                changed = True
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
    return nums
```

### flatten
![Принты](./images/lab02/img_4.png)
![Выводы](./images/lab02/img_5.png)
```python
def flatten(mat):
    res = []
    for i in mat:
        if isinstance(i, (list, tuple)):
            res = res + list(i)
        else:
            raise TypeError('Toka spiski bratan')
    return res

```

## 2
### transpose
```python
def transpose(mat):
    if any([len(mat[i]) != len(mat[i + 1]) for i in range(len(mat) - 1)]):
        raise ValueError('Ne matriza')
    res = []
    if len(mat) > 0:
        for i in range(len(mat[0])):
            res.append([mat[j][i] for j in range(len(mat))])
    return res

print(transpose([[1, 2, 3]]))
print(transpose([[1], [2], [3]]))
print(transpose([[1, 2], [3, 4]]))
print(transpose([]))
print(transpose([[1, 2], [3]]))
```
![Выводы](./images/lab02/img_6.png)

### row_sums
```python
def row_sums(mat):
    if any([len(mat[i]) != len(mat[i + 1]) for i in range(len(mat) - 1)]):
        raise ValueError('Ne matriza')
    return [sum(i) for i in mat]

print(row_sums([[1, 2, 3], [4, 5, 6]]))
print(row_sums([[-1, 1], [10, -10]]))
print(row_sums([[0, 0], [0, 0]]))
print(row_sums([[1, 2], [3]]))
```
![Выводы](./images/lab02/img_7.png)

### col_sums
```python
def col_sums(mat):
    if any([len(mat[i]) != len(mat[i + 1]) for i in range(len(mat) - 1)]):
        raise ValueError('Ne matriza')
    return [sum([mat[j][i] for j in range(len(mat))]) for i in range(len(mat[0]))]

print(col_sums([[1, 2, 3], [4, 5, 6]]))
print(col_sums([[-1, 1], [10, -10]]))
print(col_sums([[0, 0], [0, 0]]))
print(col_sums([[1, 2], [3]]))
```
![Выводы](./images/lab02/img_8.png)

## 3

```python
def check_validity(rec):
    if not isinstance(rec, tuple):
        raise TypeError('Not a tuple')
    if not isinstance(rec[0], str) or not isinstance(rec[1], str):
        raise TypeError('Not a string')
    if not isinstance(rec[2], float):
        raise TypeError('Not a float')
    if len(rec[0]) == 0 or len(rec[1]) == 0:
        raise ValueError('Empty name/group')
    if rec[2] < 0:
        raise ValueError('Negative GPA value')

def initials(name):
    name = name.strip().split()
    if not 2 <= len(name) <= 3:
        raise ValueError('Not a valid name')
    extra = ''
    if len(name) == 3:
        extra = name[2][0].upper() + '.'
    return f'{name[0].capitalize()} {name[1][0].upper()}.' + extra

def format_record(rec):
    check_validity(rec)
    return f'{initials(rec[0])}, гр. {rec[1]}, GPA: {round(rec[2], 2):.2f}'


print(format_record(("Иванов Иван Иванович", "BIVT-25", 4.6)))
print(format_record(("Петров Пётр", "IKBO-12", 5.0)))
print(format_record(("Петров Пётр Петрович", "IKBO-12", 5.0)))
print(format_record(("  сидорова  анна   сергеевна ", "ABB-01", 3.999)))
```
![Выводы](./images/lab02/img_9.png)

# Лабораторная Работа №3
## билиботека
### normalize

```python
def normalize(text: str, casefold: bool = True, yo2e:bool = True) -> str:
    """Заменяет все Ё на Е и убирает все разделительные знаки кроме пробела."""
    if casefold: text = text.casefold()
    if yo2e: text = text.replace('ё', 'е').replace('Ё', 'Е')
    text = text.replace('\n', ' ')
    text = text.replace('\r', ' ')
    text = text.replace('\t', ' ')
    return ' '.join([i for i in text.strip().split() if i != ''])

print(normalize("ПрИвЕт\nМИр\t"))
print(normalize("ёжик, Ёлка"))
print(normalize("Hello\r\nWorld"))
print(normalize("  двойные   пробелы  "))
```
![Выводы](./images/lab03/img.png)

### tokenize

```python
def tokenize(text: str) -> list[str]:
    """Разбивает текст на слова по пробелам, игнорируя при этом специальные символы."""
    res = []
    cur = ''

    for i in range(len(text)):
        if text[i].isalpha():
            cur += text[i]
        elif text[i] == '-' and 0 < i < len(text) - 1 and text[i + 1].isalpha() and text[i - 1].isalpha():
            cur += '-'
        elif cur != '':
            res.append(cur)
            cur = ''
    return res + ([cur] if cur != '' else [])

print(tokenize("привет мир"))
print(tokenize("hello,world!!!"))
print(tokenize("по-настоящему круто"))
print(tokenize("2025 год"))
print(tokenize("emoji 😀 не слово"))
print(tokenize("Straßße"))
```
![Выводы](./images/lab03/Screenshot_609.png)

### count_freq + top_n

```python
def count_freq(tokens: list[str]) -> dict[str, int]:
    """Считает кол-во каждого слова с помощью библиотеки, созданной на основе метода tokenize."""
    res = dict.fromkeys(tokens, 0)
    for token in tokens:
        res[token] += 1
    return res

def top_n(freq: dict[str, int], n: int = 5) -> list[tuple[str, int]]:
    """Выводит n-ное кол-во самых встречаемых слов в тексте."""
    return sorted([(i, freq[i]) for i in freq.keys()], key=lambda x: (-x[1], x[0]))[:n]

a = ["a","b","a","c","b","a"]
print(a := count_freq(a))
print(top_n(a, n=2))
print()
a = ["bb","aa","bb","aa","cc"]
print(a := count_freq(a))
print(top_n(a, n=2))
```
![Выводы](./images/lab03/img_2.png)

## Задание 2
# Ввод до EOF (ctrl+D)

```python
from sys import stdin
from python_labs.src.lib.text import *

text = stdin.read()
text = tokenize(normalize(text))
print('Всего слов:', len(text))
text = count_freq(text)
print('Уникальных слов:', len(text))

USE_TABLE = True

if USE_TABLE:
    col_len = max(text.values()) + 5
    text = top_n(text, n=5)
    print('слово' + ' ' * (col_len - 5) + '| частота')
    print('-' * (col_len + 9))
    for i in text:
        print(i[0] + ' ' * (col_len - len(i[0])) + '|', i[1])

else:
    print('Топ-5:')
    for i in text.keys():
        print(f'{i}: {text[i]}')
```
![Выводы](./images/lab03/img_3.png)

# Лабораторная работа №4
## Задание 1
```python
from python_labs.src.lib.text import *
from pathlib import Path
import csv
from typing import Iterable, Sequence

def ensure_parent_dir(path: str | Path) -> None:
    """Для write_csv; создаёт все директории, которых не хватает до файла."""
    Path(path[:path.rfind('/')]).mkdir(parents=True, exist_ok=True)


def read_text(path: str | Path, encoding: str = "utf-8") -> str:
    """Читает текст из данного пути, выводя его в одну строку.
    Возможен выбор другой кодировки через encoding=<...>"""
    p = Path(path)
    return normalize(p.read_text(encoding=encoding))


def write_csv(rows: Iterable[Sequence], path: str | Path, header: tuple[str, ...] | None = None) -> None:
    """Записывает данные в .csv файл по указанному пути."""
    ensure_parent_dir(path)
    p = Path(path)
    rows = list(rows)
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if header is not None:
            w.writerow(header)
        for r in rows:
            w.writerow(r)

#
project_root = 'C:/Users/sambu/PycharmProjects/PythonProject7/python_labs/'
use_path = project_root + 'data/lab04/diggers.csv'
write_csv(['ла',['бу','бу']], use_path, ('бубу','бобо'))
print(read_text(use_path, encoding="utf-8"))
use_path = __file__[:__file__.rfind('\\')] + '\\test.csv'
write_csv([('мяу','мяу'),'мяу'], use_path, ('мира','кот'))
print(read_text(use_path, encoding="utf-8"))
```
![Выводы](./images/lab04/Screenshot_624.png)
![Выводы](./images/lab04/Screenshot_625.png)
![Выводы](./images/lab04/Screenshot_626.png)

## Задание 2
### Ввод нескольких файлов организован через запятую (--in text1.txt,text2.txt)
```python
import argparse

from ..lab03.text_stats import stats_wo_table, table
from .io_text_csv import *

def analyze(arguments=None) -> None:
    """Составляет отчёт о предоставленном, если тот отсутствует - поднимает FileNotFoundError. 
    При подаче разделяет траекторию до файла на 2 для хранения индивидуальных и общих отсчётов.\n
    arg-и: (<Any>, str)\n
    \tsrc_file_paths: пути до файлов, по умолчанию ./data/input.txt\n
    \tout_file_path: путь до отчёта, по умолчанию ./data/report.txt\n
    \tencoding: кодировка, при случаях, когда кодировка читаемых файлов не utf-8"""
    if arguments is None:
        arguments = {}
    src_file_paths = (Path(__file__[:-14] + 'data\\input.txt'),)
    out_file_path = Path(__file__[:-14] + 'data\\report.csv')
    enc = 'utf-8'
    if 'srcs' in arguments.keys(): src_file_paths = arguments['srcs']
    if 'out' in arguments.keys(): out_file_path = arguments['out']
    if 'enc' in arguments.keys(): enc = arguments['enc']
    result = []
    for cur_file in src_file_paths:
        print()
        print(cur_file)
        if not Path.exists(cur_file):
            raise FileNotFoundError(f"Файл {cur_file} не найден.")
        text = tokenize(normalize(read_text(cur_file, enc)))
        text = stats_wo_table(text)
        table(text)
        text = top_n(text, len(text))
        cur_file = str(cur_file)
        result.append((cur_file[cur_file.rfind('\\') + 1:], text))
    result.sort(key=lambda x: x[0])
    if len(result) < 2:
        write_csv((result[0][1] if len(result) == 1 else []), out_file_path, ('words', 'count'))
    else:
        result_plus = []
        for i in result:
            result_plus.extend([(i[0], j[0], j[1]) for j in i[1]])
        out_file_individual = out_file_path.with_name(f"{out_file_path.stem}_individual{out_file_path.suffix}")
        write_csv(result_plus, out_file_individual, ('file', 'words', 'count'))
        result_plus_ultra= {}
        for i in result_plus:
            if i[1] not in result_plus_ultra: result_plus_ultra[i[1]] = i[2]
            else: result_plus_ultra[i[1]] += i[2]
        result_plus_ultra = sorted([(i, result_plus_ultra[i]) for i in result_plus_ultra], key=lambda x: [-x[1], x[0]])
        out_file_total = out_file_path.with_name(f"{out_file_path.stem}_total{out_file_path.suffix}")
        write_csv(result_plus_ultra, out_file_total, ('words', 'count'))


parser = argparse.ArgumentParser()
parser.add_argument("--in", dest="src_override")
parser.add_argument("--out", dest="out_override")
parser.add_argument("--encoding", dest="enc_override")
args = parser.parse_args()
# print(args.src_override)
# print(args.out_override)
# print(list(map(lambda x: Path(__file__[:-14] + x), args.src_override.split(','))))
active_args = {}
if args.src_override is not None: active_args['srcs'] = list(map(lambda x: Path(__file__[:-14] + x),
                                                                 args.src_override.split(',')))
if args.out_override is not None: active_args['out'] = Path(__file__[:-14] + args.out_override)
if args.enc_override is not None: active_args['enc'] = args.enc_override
analyze(active_args)
```
### input
```text
a aaaa a aaa a a  aaaaa aaaa a a a a  a a
a aa  a a               a   aaaa    a   aa  a   a    a
                aa a a aaa a a a aaaaaaa a
```
### input2
```text
b b b b   b bbb b bbbbbb   bb b b   bbbb  b bbbb    bbbb b bbb b    b   b   b   bb
            bb b bbbb b b b b b b       b   b  b b b b bbbbb
            bbb b bbbbb   b b b  b bbbb bb   b b b   b
```
![Консоль](images/lab04/Screenshot_634.png)
![первый вывод](images/lab04/Screenshot_635.png)
![Консоль](images/lab04/Screenshot_636.png)

# Лабораторная №5
## Задание А
### файл
```python
import json, csv
from pathlib import Path

def check_errors(json_path, csv_path, file_type):
    if json_path.suffix != '.json':
        raise ValueError('Файл не типа JSON.')
    if csv_path.suffix != '.csv':
        raise ValueError('Файл не типа CSV.')
    read_path = json_path if file_type == 'json' else csv_path
    if read_path.exists():
        with open(read_path, encoding='utf-8') as read_file:
            if read_file.read().strip() == '':
                raise ValueError(f'Файл {file_type.upper()} пустой.')
    else:
        raise FileNotFoundError(f'Файл {file_type.upper()} не существует.')


def json_to_csv(json_path: Path|str, csv_path: Path|str):
    """Превращает json в csv."""
    json_path = Path(json_path)
    csv_path = Path(csv_path)
    check_errors(json_path, csv_path, 'json')
    with open(json_path, encoding="utf-8") as json_file:
        try:
            json_res = json.load(json_file)
        except json.decoder.JSONDecodeError:
            raise
    with open(csv_path, mode="w", encoding="utf-8", newline='') as csv_file:
        csv_res = csv.DictWriter(csv_file, fieldnames=json_res[0].keys())
        csv_res.writeheader()
        for row in json_res:
            csv_res.writerow(row)

def csv_to_json(csv_path, json_path):
    """Превращает csv в json."""
    json_path = Path(json_path)
    csv_path = Path(csv_path)
    check_errors(json_path, csv_path, 'csv')
    with open(csv_path, encoding='utf-8') as csv_file:
        csv_res = list(csv.DictReader(csv_file))
        if not all([None not in set(list(map(lambda x: x.strip(), i.keys()))) and
                    '' not in set(list(map(lambda x: x.strip(), i.keys()))) for i in csv_res]):
            raise ValueError('Пустой заголовок CSV.')
    with open(json_path, mode='w', encoding='utf-8') as json_file:
        json.dump(csv_res, json_file, ensure_ascii=False, indent=2)


# test cases
if __name__ == '__main__':
    path = __file__[:__file__.find('src')] + 'data/lab05/'
    csv_to_json(path + 'samples/people.csv', path + 'out/people_from_csv.json')
    json_to_csv(path + 'samples/people.json', path + 'out/people_from_json.csv')

    csv_to_json(path + 'samples/cities.csv', path + 'out/cities_from_csv.json')
```
### cities.csv
```
Мурманск, Подольск, Рим,,Муромск
,,Нью-Юорк,,Ярославль
Москва, Краснодар, Омск, Санкт-Петербург,Мухосранск
Сан-Франциско,,Магнитогорск,
Детроит,,Волгоград
```
#### При его открытии:
![Error](images/lab05/Screenshot_644.png)
### people.csv
```csv
Имя,Возраст
Ваня,39
Вика,67
Берн,-1.5
```
### people.json
```json
[{"Имя": "Ольга", "Возраст":  84},{"Имя": "Платон", "Возраст":  21},{"Имя": "Егор", "Возраст":  67}]
```
### people_from_csv.json
```json
[
  {
    "Имя": "Ваня",
    "Возраст": "39"
  },
  {
    "Имя": "Вика",
    "Возраст": "67"
  },
  {
    "Имя": "Берн",
    "Возраст": "-1.5"
  }
]
```
### people_from_json.csv
```csv
Имя,Возраст
Ольга,84
Платон,21
Егор,67
```

## Задание B
### Файл
```python
import csv
from xlsxwriter import Workbook
from pathlib import Path
from .json_csv import check_errors


def csv_to_xlsx(csv_path: str, xlsx_path: str) -> None:
    csv_path = Path(csv_path)
    xlsx_path = Path(xlsx_path)
    check_errors(csv_path, 'a.json', 'csv')
    wb = Workbook(xlsx_path)
    ws = wb.add_worksheet('Sheet1')

    with open(csv_path, encoding='utf-8') as f:
        reader = csv.reader(f)
        row = 0
        for row_data in reader:
            for col, cell in enumerate(row_data):
                ws.write(row, col, cell)
            row += 1
    wb.close()



if __name__ == "__main__":
    path = __file__[:__file__.find('src')] + 'data/lab05/'
    csv_to_xlsx(path + 'samples/people.csv', path + 'out/people_from_csv.xlsx')
```
### people_from_csv.xlsx
![xlsx](images/lab05/Screenshot_643.png)

# Лабараторная работа №6
## Задание 1
### cli_text.py
```python
import argparse
from pathlib import Path
from ..lab03.text_stats import table

def main():
    parser = argparse.ArgumentParser(description="CLI‑утилиты лабораторной №6")
    subparsers = parser.add_subparsers(dest="command")

    # подкоманда cat
    cat_parser = subparsers.add_parser("cat", help="Вывести содержимое файла")
    cat_parser.add_argument("--input", required=True)
    cat_parser.add_argument("-n", action="store_true", help="Нумеровать строки")

    # подкоманда stats
    stats_parser = subparsers.add_parser("stats", help="Частоты слов")
    stats_parser.add_argument("--input", required=True)
    stats_parser.add_argument("--top", type=int, default=5, help="Количество слов для сводки, изначально 5")

    args = parser.parse_args()

    file_path = (Path(__file__).resolve().parent / args.input).resolve()
    if args.command == "cat":
        with open(file_path, encoding='utf-8') as file:
            line_num = 0
            for line in file:
                line_num += 1
                if args.n:
                    print(f'{line_num} {line.strip()}')
                else:
                    print(line.strip())
    elif args.command == "stats":
        with open(file_path, encoding='utf-8') as file:
            table(file.read(), needs_tokenizing=True, top=args.top)


if __name__ == '__main__':
    main()
```
### файл text_cat.txt
```txt
This
is a text
in multiple lines
named
text_cat.txt
```
### запуск cat
![cat_out](images/lab06/Screenshot_679.png)
### cat --help
![cat_help](images/lab06/Screenshot_680.png)
### запуск stats
![stats_out](images/lab06/Screenshot_678.png)
### stats --help
![stats_help](images/lab06/Screenshot_681.png)
## Задание 2
### cli_convert.py
```python
import argparse
from ...src.lab05.json_csv import json_to_csv, csv_to_json
from ...src.lab05.csv_xlsx import csv_to_xlsx
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Конвертеры данных")
    sub = parser.add_subparsers(dest="cmd")

    p1 = sub.add_parser("json2csv")
    p1.add_argument("--in", dest="input", required=True)
    p1.add_argument("--out", dest="output", required=True)

    p2 = sub.add_parser("csv2json")
    p2.add_argument("--in", dest="input", required=True)
    p2.add_argument("--out", dest="output", required=True)

    p3 = sub.add_parser("csv2xlsx")
    p3.add_argument("--in", dest="input", required=True)
    p3.add_argument("--out", dest="output", required=True)

    args = parser.parse_args()

    in_path = (Path(__file__).resolve().parent / args.input).resolve()
    out_path = (Path(__file__).resolve().parent / args.output).resolve()
    if args.cmd == "json2csv":
        json_to_csv(in_path, out_path)
    if args.cmd == "csv2json":
        csv_to_json(in_path, out_path)
    if args.cmd == "csv2xlsx":
        csv_to_xlsx(in_path, out_path)


if __name__ == "__main__":
    main()
```
### смысла показывать запуски нет, т.к. --help не нужен, а сама работа зависит от 5-й лабы.
#### json2csv: json2csv --in ../../data/lab05/samples/people.json --out ../../data/lab06/out/people_from_json.csv
#### csv2json: csv2json --in ../../data/lab05/samples/people.csv --out ../../data/lab06/out/people_from_csv.json
#### csv2xlsx: csv2xlsx --in ../../data/lab05/samples/people.csv --out ../../data/lab06/out/people_from_csv.xlsx

# Лабараторная работа №7
## Задание 1
### search.py
```python
def linear_search(nums: list, x: int) -> int:
    for i, num in enumerate(nums):
        if num == x:
            return i
    return -1


def binary_search(sorted_nums: list, x: int) -> int:
    low, high = 0, len(sorted_nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_nums[mid] < x:
            low = mid + 1
        elif sorted_nums[mid] > x:
            high = mid - 1
        else:
            return mid
    return -1


def two_sum_brute(nums:list, target:int) -> tuple[int, int] | None:
    for i, num1 in enumerate(nums):
        for j, num2 in enumerate(nums[i + 1:]):
            if num1 + num2 == target:
                return i, j
    return None


def two_sum_fast(nums:list, target:int) -> tuple[int, int] | None:
    checked = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in checked:
            return checked[need], i
        checked[num] = i
    return None
```
## Задание 2
### sorting.py
```python
def bubble_sort(nums: list) -> list:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums) - 1):
            if nums[i] > nums[j + 1]:
                nums[i], nums[j + 1] = nums[j + 1], nums[i]
    return nums


def insertion_sort(nums: list) -> list:
    for i in range(1, len(nums)):
        cur = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > cur:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = cur
    return nums


def selection_sort(nums: list) -> list:
    for i in range(len(nums) - 1):
        start_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[start_index]:
                start_index = j
        nums[start_index], nums[i] = nums[i], nums[start_index]
    return nums
```
## Задание 3
### check.py
```python
from random import randint
from .search import *

def check_sorting(fn, trials=100) -> None:
    for _ in range(trials):
        current_test = [randint(0,1000) for _ in range(randint(1,100))]
        assert fn(current_test) == sorted(current_test), f'Function failed to sort at {current_test}'


def check_search() -> None:
    current_test = [randint(0, 1000) for _ in range(randint(1, 100))]
    target = current_test[randint(0, len(current_test) - 1)]
    assert linear_search(current_test, target) == current_test.index(target), f'linear_search failed at {current_test} with target {target}'
    assert binary_search(current_test, target) == current_test.index(target), f'binary_search failed at {current_test} with target {target}'


def check_two_sum(trials=100) -> None:
    for _ in range(trials):
        current_test = [randint(0, 1000) for _ in range(randint(1, 100))]
        index1 = randint(0, len(current_test) - 1)
        index2 = randint(0, len(current_test) - 1)
        while index2 == index1: index2 = randint(0, len(current_test) - 1)
        target_sum = current_test[index1] + current_test[index2]
        assert (two_sum_brute(current_test, target_sum) == index1, index2), f'two_sum_brute failed to find at {current_test} with target sum {target_sum} and target indexes {index1} and indexes {index1, index2}'
        assert (two_sum_fast(current_test, target_sum) == index1, index2), f'two_sum_fast failed to find at {current_test} with target sum {target_sum} and target indexes {index1} and indexes {index1, index2}'
```
## Задание 4
### bench.py
```python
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
```
### bench.csv
```csv
task,n,impl,seconds,sort_time
sort_3,1000,sorted,0.0001
sort_3,10000,sorted,0.0010
sort_3,100000,sorted,0.0149
sort_3,1000,bubble_sort,0.0286
sort_3,10000,bubble_sort,2.8521
sort_3,100000,bubble_sort,>60сек
sort_3,1000,selection_sort,0.0186
sort_3,10000,selection_sort,1.7884
sort_3,100000,selection_sort,>60сек
sort_3,1000,insertion_sort,0.0001
sort_3,10000,insertion_sort,0.0011
sort_3,100000,insertion_sort,0.0123
random,10000,linear_search,35.75442040001508
binary_search, 10000,binary_search,0.02661529998295009,0.015329599962569773
random,1000,two_sum_fast,0.10673210001550615
random,1000,two_sum_brute,25.639853399945423
random,10000,two_sum_fast,0.9978257999755442
random,10000,two_sum_brute,3329.859256399912
```
### Выводы
#### 1. Пузырёк замедляется в 100 раз при увеличении n в 10 раз т.к. его асимптотика представляет O(n^2), а у sorted O(n*log(n))
#### 2. Бинарный поиск бесполезен на неотсортированном массиве, тк среднее число крайних чисел может не состоять из двух меньших чисел, соответственно пропуская большие числа. Окупается когда список отсортирован, потому что его асимптотика O(log(n)), а у линейного O(n)
#### 3. Всё ок

# Лабораторная работа №8
## Задание 1
### models.py
```python
from datetime import datetime, date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}

    validate_student(rec)

    rec["gpa"] = float(rec["gpa"])

    return rec


def validate_student(rec) -> None:
    if not isinstance(rec, dict):
        raise ValueError("Student record must be a dictionary")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Student record must contain fields: 'fio', 'birthdate', 'group', 'gpa'")

    if not isinstance(rec["fio"], str): raise TypeError("fio must be a string")
    if rec["fio"] == '': raise ValueError("fio must not be empty")

    if not isinstance(rec["birthdate"], str): raise TypeError("birthdate must be a string")

    try:
        if date.today() < date.fromisoformat(rec["birthdate"]):
            raise ValueError("birthdate must not be in the future")
    except ValueError: raise ValueError("birthdate must be in an ISO format YYYY-MM-DD")

    if not isinstance(rec["group"], str): raise TypeError("group must be a string")
    if rec["group"] == '': raise ValueError("group must not be empty")

    if not isinstance(rec["gpa"], (int, float)): raise ValueError("gpa must be a number")
    if not (0 <= rec["gpa"] <= 5): raise ValueError("gpa must be withing a range from 0 to 5")


def student_age(rec, today=None):
    validate_student(rec)

    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age


def student_to_dict(rec):
    validate_student(rec)

    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"]
    }


def student_from_dict(d):
    rec = {
        "fio": d["fio"],
        "birthdate": d["birthdate"],
        "group": d["group"],
        "gpa": d["gpa"]
    }
    validate_student(rec)

    return rec


def format_student(rec):
    validate_student(rec)
    return f"Имя: {rec["fio"]}, Группа: {rec["group"]}, Оценка: {rec["gpa"]}"


def update_student(rec, **fields) -> STUDENT_FIELDS:
    validate_student(rec)
    if not all([field in STUDENT_FIELDS for field in fields.keys()]):
        raise KeyError("Student record must only contain fields: 'fio', 'birthdate', 'group', 'gpa'")
    for field in fields.keys():
        rec[field] = fields[field]
    validate_student(rec)
    return rec
```
## Задание 2
### serialize.py
```python
import json
from pathlib import Path
from .models import student_to_dict, student_from_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    data = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def students_from_json(path: str | Path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of students")
    students = []
    for i, record in enumerate(data, start=1):
        try:
            student = student_from_dict(record)
            students.append(student)
        except Exception as err:
            raise ValueError(f"Incorrect entry №{i}: {err}") from err
    return students


if __name__ == "__main__":
    path = Path(__file__ + "../../../../data/lab08/students_input.json").resolve()
    result = students_from_json(path)
    path2 = Path(__file__ + "../../../../data/lab08/students_output.json").resolve()
    students_to_json(result, path2)
    path3 = Path(__file__ + "../../../../data/lab08/students_bad.json").resolve()
    students_from_json(path3)
```
## файлы
### students_input.json
```json
[{
  "fio": "Geroi Aranid Yernov",
  "group": "Dungeon-5-2-3",
  "gpa": 2.6,
  "birthdate": "2020-04-05"
},{
  "fio": "BdsdjFBdd fgsdfg gdf",
  "group": "Dungeon-5-24-3",
  "gpa": 2.6,
  "birthdate": "2020-04-05"
}]
```
### students_output.json
```json
[
  {
    "fio": "Geroi Aranid Yernov",
    "birthdate": "2020-04-05",
    "group": "Dungeon-5-2-3",
    "gpa": 2.6
  },
  {
    "fio": "BdsdjFBdd fgsdfg gdf",
    "birthdate": "2020-04-05",
    "group": "Dungeon-5-24-3",
    "gpa": 2.6
  }
]
```
### students_bad.json
```json
[{
  "fio": "Geroi Aranid Yernov",
  "group": "Dungeon-5-2-3",
  "gpa": 2.6,
  "birthdate": "2020-4-05"
},{
  "fio": "BdsdjFBdd fgsdfg gdf",
  "group": "Dungeon-5-24-3",
  "gpa": 2.6,
  "birthdate": "2020-04-05"
}
]
```
### При запуске
![error](images/lab08/Screenshot_698.png)