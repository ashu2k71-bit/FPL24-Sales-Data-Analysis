
# FPL24: Sales Data Analysis and Category Report

## Description
A Python program that calculates sales revenue, identifies the top product and generates category-wise reports using Pandas and Seaborn.

## How to Run

```bash
pip install pandas matplotlib seaborn
python main.py
```

## Sample Test Case 1: Repeated Products

### Input
```text
5
Laptop Electronics 2 50000
Mouse Electronics 5 500
Laptop Electronics 1 50000
Shirt Clothing 4 1000
Rice Grocery 10 100
```

### Output
```text
Total Revenue: 157500.00
Top Product: Laptop 150000.00
Category-wise Revenue:
Clothing: 4000.00
Electronics: 152500.00
Grocery: 1000.00
```

## Sample Test Case 2: Tied Product Revenue

### Input
```text
3
Pen Stationery 10 20
Book Stationery 2 100
Bag Accessories 1 150
```

### Output
```text
Total Revenue: 550.00
Top Product: Book 200.00
Category-wise Revenue:
Accessories: 150.00
Stationery: 400.00
```

## Sample Test Case 3: Decimal and Zero Prices

### Input
```text
3
Apple Fruits 4 12.50
Milk Dairy 2 30.25
Banana Fruits 5 0
```

### Output
```text
Total Revenue: 110.50
Top Product: Milk 60.50
Category-wise Revenue:
Dairy: 60.50
Fruits: 50.00
```

## Generated Files

Both files were generated using Sample Test Case 1.

- category_report.csv
- category_sales.png

## Category Sales Chart

![Category Sales Chart](category_sales.png)
