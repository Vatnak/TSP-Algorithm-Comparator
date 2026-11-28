# TSP Algorithm Comparator

**COSC 251 – Data Structures | Fall 2026**

**American University of Phnom Penh (AUPP)**

**Group 3**

## 1. Project Overview

The **TSP Algorithm Comparator** is a Python-based academic project that implements and compares two algorithms for solving the Traveling Salesman Problem (TSP): **Brute Force** and **Nearest Neighbor**.

The Traveling Salesman Problem involves finding the shortest possible route that visits every city exactly once and returns to the starting city.

This project focuses on evaluating how the two algorithms differ in terms of:

- Total route distance
- Execution time
- Computational complexity
- Solution accuracy
- Performance with increasing numbers of cities

## 2. Project Objectives

1. Understand the Traveling Salesman Problem and its NP-hard classification.
2. Implement Brute Force and Nearest Neighbor algorithms in Python.
3. Represent cities and distances using a distance matrix.
4. Compare exact and heuristic algorithmic approaches.
5. Evaluate performance using different dataset sizes.
6. Analyze the advantages and limitations of both algorithms.

## 3. Algorithms

### Brute Force

Brute Force is an exact algorithm that examines all possible routes to determine the shortest one.

- **Time Complexity:** O(n!)
- **Advantage:** Guarantees the optimal solution.
- **Limitation:** Computationally expensive for large datasets.

### Nearest Neighbor

Nearest Neighbor is a greedy heuristic that repeatedly selects the closest unvisited city until all cities have been visited.

- **Time Complexity:** O(n²)
- **Advantage:** Faster and more practical for larger datasets.
- **Limitation:** Does not guarantee the optimal solution.

## 4. Technologies and Data Structures

- **Programming Language:** Python 3
- **Interface:** Command-Line Interface (CLI)
- **Data Structures:** Python lists and 2D distance matrices
- **Data Format:** JSON for prepared datasets
- **Version Control:** Git and GitHub

The project is designed to use Python's standard library where possible.

## 5. Project Structure

```text
TSP-Project-DataStructure/
│
├── main.py
├── data.py
├── brute_force.py
├── nearest_neighbor.py
├── benchmark.py
│
├── datasets/
│   ├── small_5.json
│   ├── small_8.json
│   ├── small_10.json
│   ├── large_20.json
│   ├── large_50.json
│   └── large_100.json
├── tests/
│   ├── test_brute_force.py
│   └── test_nearest_neighbor.py
├── results/
│   ├── benchmark_results.csv
│   └── graphs/
├── docs/
│   ├── Instruction/
│   └── report/
├── Slide/
│
├── README.md
├── requirements.txt
└── .gitignore
```

### File Descriptions

| File / Folder | Responsibility |
|---|---|
| `main.py` | Main program and command-line interface |
| `data.py` | Distance matrix, data loading, saving, generation, and validation |
| `brute_force.py` | Brute Force algorithm implementation |
| `nearest_neighbor.py` | Nearest Neighbor algorithm (and best-start version) |
| `benchmark.py` | Performance analysis: times both algorithms and saves a table and graphs |
| `datasets/` | Prepared JSON datasets with 5, 8, 10, 20, 50 and 100 cities |
| `tests/` | Unit tests for the algorithms |
| `results/` | Benchmark table (`benchmark_results.csv`) and graphs (`graphs/`) |
| `docs/` | Project instructions (`Instruction/`) and research report (`report/`) |
| `Slide/` | Presentation slides (PDF) |

## 6. Requirements
 
- Python 3.9 or newer
- The main program uses only the Python standard library, so nothing needs to be installed to run it.
- `matplotlib` is only needed for the graphs in the performance analysis:
```bash
pip install -r requirements.txt
```
 
## 7. How to Run
 
1. Download or clone the project and open the project folder in a terminal (or VS Code).
2. Make sure `main.py`, `data.py`, `brute_force.py`, `nearest_neighbor.py` and the `datasets/` folder are in the same folder.
3. Start the program:
```bash
python main.py
```
 
On macOS or Linux, use `python3 main.py` if `python` does not work.
 
## 8. Using the Program
 
The program is menu-driven. Type the number of an option and press Enter.
 
### Main menu
 
```text
1) Choose dataset
2) Run algorithm
3) Exit
```
 
### Step 1: Choose a dataset
 
| Option | Description |
|---|---|
| 1 | Prepared dataset: pick one of the JSON files in `datasets/` |
| 2 | Load a JSON file from a path you type |
| 3 | Enter city names and distances manually |
| 4 | Generate a random dataset (2 to 100 cities) |
 
### Step 2: Run an algorithm
 
| Option | Description |
|---|---|
| 1 | Brute Force (exact) |
| 2 | Nearest Neighbor (fast heuristic) |
| 3 | Nearest Neighbor- best start city|
| 4 | Compare Brute Force and Nearest Neighbor |
 
For options 1, 2 and 4, you also choose the start city from a numbered list.
 
### Output
 
For each run the program displays:
 
- The route (starting and ending at the start city)
- The total distance
- The execution time in seconds
- For option 4, how much longer the Nearest Neighbor route is compared with the optimal route
### Example session
 
```text
[No dataset loaded]
1) Choose dataset
2) Run algorithm
3) Exit
Choose: 1
1) Prepared dataset (datasets/ folder)
2) Load JSON file from a path
3) Enter cities and distances manually
4) Generate random dataset
Choose: 1          (prepared dataset)
  1) small_5.json
  2) small_8.json
  3) small_10.json
  4) large_20.json
  5) large_50.json
  6) large_100.json
Pick a file: 2     (small_8.json)
 
[Dataset loaded: 8 cities]
1) Choose dataset
2) Run algorithm
3) Exit
Choose: 2          (run algorithm)
1) Brute Force (exact)
2) Nearest Neighbor (fast heuristic)
3) Nearest Neighbor - best start city
4) Compare Brute Force and Nearest Neighbor
Choose: 4          (compare both)
Choose start city number: 1
 
Algorithm : Brute Force
Route     : City1 -> City6 -> City5 -> City4 -> City8 -> City3 -> City2 -> City7 -> City1
Distance  : 280.85
Time      :  0.004493 seconds
Algorithm : Nearest Neighbor
Route     : City1 -> City7 -> City2 -> City6 -> City5 -> City4 -> City8 -> City3 -> City1
Distance  : 294.71
Time      : 0.000023 seconds
Nearest Neighbor is 4.94% longer than the optimal route.
```

Execution times will differ slightly on other computers.

## 9. Custom Input

There are three ways to give the program your own cities.

### Option A: JSON file (menu 1 → 2)

Create a `.json` file with two keys:

- `cities`: a list of unique city names
- `matrix`: an n × n list of distances, where `matrix[i][j]` is the distance from city `i` to city `j`

The matrix must be square, symmetric (`matrix[i][j] == matrix[j][i]`), have `0` on the diagonal, and contain no negative numbers. Invalid files are rejected with an error message explaining the problem.

### Option B: Type it in (menu 1 → 3)

Enter the number of cities, their names, and the distance between each pair. The program fills in the symmetric matrix for you.

### Option C: Random dataset (menu 1 → 4)

Enter a number of cities (2 to 100) and the program places them at random points and calculates the distances.

> **Note:** Brute Force is limited to **10 cities** because its running time grows factorially (O(n!)). For larger inputs, use Nearest Neighbor.

### Example input and expected output

Save this as `example.json`:

```json
{
  "cities": ["A", "B", "C", "D"],
  "matrix": [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
  ]
}
```

Load it with **1 → 2** and type the path. Then choose **2 → 4** (compare both) and start city **1** (A):

```text
Algorithm : Brute Force
Route     : A -> B -> D -> C -> A
Distance  : 80.00
Time      : 0.000012 seconds

Algorithm : Nearest Neighbor
Route     : A -> B -> D -> C -> A
Distance  : 80.00
Time      : 0.000006 seconds

Nearest Neighbor is 0.00% longer than the optimal route.
```

You can check this by hand. With A fixed as the start, there are only three different round trips:

| Route | Total distance |
|---|---|
| A → B → C → D → A | 10 + 35 + 30 + 20 = 95 |
| A → B → D → C → A | 10 + 25 + 30 + 15 = **80** (shortest) |
| A → C → B → D → A | 15 + 35 + 25 + 20 = 95 |

## 10. Running the Tests

From the project folder:

```bash
python -m unittest discover tests
```

All tests should pass (`OK`). The tests check that Brute Force finds the known shortest distance (80 for the 4-city example above, and 219.03, 280.85 and 305.92 for `small_5.json`, `small_8.json` and `small_10.json`), and that Nearest Neighbor returns valid routes.

## 11. Running the Benchmark

The benchmark runs both algorithms on every dataset in `datasets/`, checks every route, and measures execution time.

```bash
pip install -r requirements.txt     # only needed for the graphs
python benchmark.py --extra
```

- `--extra` also tests 4, 6, 7 and 9 cities so the growth of Brute Force is easier to see.
- `--no-graphs` prints and saves only the table.

Results are saved to:

- `results/benchmark_results.csv`: execution time, distance, and how much longer Nearest Neighbor is than the optimal route
- `results/graphs/`: four graphs (time vs. number of cities, distance comparison, accuracy gap, Nearest Neighbor time)

Brute Force is skipped for 20, 50 and 100 cities because it would take far too long. Brute Force on 10 cities takes a few tenths of a second.
