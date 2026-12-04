# Order Management System — Version 1.0

## Project Overview

A Python-based order management system that processes customer orders, manages inventory, tracks customer activity, and generates sales statistics.

This project was developed as part of my Python learning journey, with a strong focus on problem-solving, logical thinking, program design, and independent implementation with guided review.

## Main Features

- Process customer orders sequentially.
- Check product availability and stock quantities.
- Accept or reject orders based on inventory conditions.
- Update remaining stock without modifying the original inventory.
- Calculate individual order costs and total revenue.
- Handle free products correctly.
- Handle unavailable and unknown products.
- Generate detailed order reports.
- Track customer spending and order statistics.
- Classify customers as VIP, REGULAR, or STANDARD.
- Identify out-of-stock products.
- Calculate total accepted and rejected orders.

## Python Concepts Used

- Variables and data types
- Lists and nested lists
- List indexing
- List manipulation using append()
- For loops and nested loops
- range() and len()
- Conditional statements: if, elif, and else
- Boolean flags
- Logical and comparison operators
- Arithmetic operations
- Counters and accumulators
- Break statements
- String comparisons

## Development Approach

The system was developed in three main stages:

1. Order processing and inventory management.
2. Customer aggregation and classification.
3. Final reporting and sales statistics.

During development, the program was tested with different datasets and edge cases. Logical errors were identified and corrected, and parts of the original design were improved.

## Testing

The system was tested against several scenarios:

- Repeated customer orders.
- Insufficient stock.
- Unknown products.
- Products with zero initial stock.
- Free products.
- Changes in customer classifications.
- Complete stock depletion.

### Final Test Results

| Metric | Result |
|---|---:|
| Total orders | 16 |
| Accepted orders | 11 |
| Rejected orders | 5 |
| Total revenue | 3950 |

## Technologies

- Python
- Visual Studio Code
- Windows 11

## Current Limitations

This version intentionally uses fundamental Python concepts only.

It does not use user-defined functions, dictionaries, classes, databases, or external libraries.

The system operates on predefined datasets, assumes valid input data, and displays its results in the terminal.

## Future Improvements

- Organize the code using functions.
- Improve data structures using dictionaries.
- Add input validation.
- Introduce interactive order management.
- Implement persistent data storage.
- Improve report formatting.

## Learning Objective

The main objective of this project is not simply to produce working code, but to develop the ability to analyze problems, design solutions, identify logical errors, and build reliable programs.

This first version will be preserved as a milestone in my programming journey and as a reference for future improvements.
