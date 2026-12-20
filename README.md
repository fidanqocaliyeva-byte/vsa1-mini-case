# E-Commerce Sorting and Searching Engine

### Product Sorting and Price Range Search Using Python

## 1. Project Overview

This project focuses on implementing and comparing sorting algorithms in an e-commerce product management system.

The system allows users to sort products according to their prices and search for products within a specified price range.

The main objective is to evaluate the performance, efficiency, and stability of different sorting algorithms under various input conditions.

## 2. Implemented Algorithms

Three sorting algorithms are implemented from scratch without using built-in sorting functions such as `sort()` or `sorted()` in the actual sorting implementations.

- **Insertion Sort:** A simple sorting algorithm that performs efficiently on small or nearly sorted datasets.
- **Merge Sort:** A divide-and-conquer algorithm that provides stable sorting with O(n log n) time complexity.
- **Quick Sort:** A partition-based sorting algorithm that offers O(n log n) average-case performance.

## 3. Project Features

- Product data generation
- Sorting products by price
- Insertion Sort implementation
- Merge Sort implementation
- Quick Sort implementation
- Sorting stability comparison
- Price range searching using Binary Search
- Execution time measurement
- Unit testing and edge case testing
- Performance comparison charts
- CSV-based benchmark results

## 4. Project Structure

```text
E-Commerce-Sorting-Engine/
│
├── main.py
├── sorting_algorithms.py
├── product_generator.py
├── benchmark.py
├── tests.py
├── plot_results.py
├── online_demo.py
├── README.md
│
└── results/
    ├── benchmark_results.csv
    ├── random_comparison.png
    ├── ascending_comparison.png
    └── descending_comparison.png
```

## 5. Technologies Used

- Python 3
- Visual Studio Code
- Matplotlib
- CSV
- GitHub

## 6. Experimental Analysis

The algorithms are evaluated using three different input conditions:

1. Random input
2. Ascending sorted input
3. Descending sorted input

Different dataset sizes are used to observe how execution time changes as the number of products increases.

The execution time is measured in milliseconds using Python's `time.perf_counter()` function.

The experimental results are stored in a CSV file and visualized using Matplotlib.

## 7. Algorithm Complexity Analysis

| Algorithm | Best Case | Average Case | Worst Case |
|---|---|---|---|
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |

### Stability Comparison

- Insertion Sort: Stable
- Merge Sort: Stable
- Quick Sort: Not guaranteed to be stable

Stability means that products with equal prices maintain their original relative order after sorting.

## 8. Testing

The project includes six main test scenarios:

1. Empty dataset
2. Single element
3. Duplicate product prices
4. Negative and zero prices
5. Already sorted dataset
6. Reverse sorted dataset

Additional tests verify sorting stability and price range searching.

## 9. How to Run the Project

### Install the required package

```bash
pip install matplotlib
```

### Run the main program

```bash
python main.py
```

### Run unit tests

```bash
python tests.py
```

### Run performance experiments

```bash
python benchmark.py
```

### Generate performance charts

```bash
python plot_results.py
```

## 10. Conclusion

This project demonstrates the practical application of sorting and searching algorithms in an e-commerce environment.

By comparing Insertion Sort, Merge Sort, and Quick Sort, the project evaluates how algorithm selection affects execution time and sorting stability.

The experimental results help identify the advantages and limitations of each algorithm under different input conditions.

---

**Project:** E-Commerce Sorting and Searching Engine  
**Programming Language:** Python  
**Project Type:** Individual Applied Programming Portfolio and Mini-Case Study
