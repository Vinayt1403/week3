Sales Data Analysis Using Python (Pandas)
Week 3: Introduction to Data Analysis
1. Project Overview
Project Title:
Sales Data Analysis Using Python
Project Description:
This project focuses on analysing a real-world sales dataset using Python and the Pandas library. The dataset contains sales transactions with details such as date, product, customer, region, and sales value. The project demonstrates how raw data can be cleaned, analysed, and converted into meaningful insights.
Objectives:
•	Understand basic data analysis concepts
•	Load and explore CSV datasets using Pandas
•	Handle missing values
•	Calculate average, highest, and lowest values for numerical columns
•	Save cleaned data to a new CSV
________________________________________
2. Theory Concepts Covered
What is Data Analysis?
Data analysis is the process of inspecting, cleaning, transforming, and modelling data to extract useful information and support decision-making.
Importance of Data Analysis:
•	Helps organizations understand sales performance
•	Identifies patterns in product sales and revenue
•	Supports data-driven business decisions
Pandas Library:
Pandas is a Python library for data analysis that provides:
•	Excel-like data manipulation
•	Easy CSV file handling
•	Built-in functions for statistics and summaries
________________________________________
3. Dataset Description
Dataset Name:
sales_data.csv
Dataset Structure:
•	Rows: 100
•	Columns: 7
Column Details:
Column Name	Description
Date	Date of the sales transaction
Product	Name of the product sold
Quantity	Number of units sold
Price	Price per unit
Customer_ID	Unique identifier for customers
Region	Sales region
Total_Sales	Total revenue for each transaction
________________________________________
4. Technical Requirements
•	Programming Language: Python
•	Library Used: Pandas
•	File Type: CSV
•	Platform: Windows
________________________________________
5. Setup Instructions
Step 1: Install Python
Download and install Python from the official website.
Step 2: Install Pandas Library
Open Command Prompt or Terminal and run:
pip install pandas
Step 3: Project Folder Structure
sales-data-analysis/
│
├── sales_analysis.py
├── sales_data.csv
├── cleaned_sales_data.csv
├── analysis_report.md
├── requirements.txt
________________________________________
6. Code Structure Explanation
The code performs the following steps:
1.	Load the dataset from CSV into a Pandas DataFrame
2.	Display the first few rows for a quick preview
3.	Check basic dataset information (columns, rows, data types)
4.	Find and handle missing values in Total_Sales
5.	Calculate average, highest, and lowest values for numerical columns (Quantity, Price, Total_Sales)
6.	Save the cleaned dataset as cleaned_sales_data.csv
________________________________________
7. Data Cleaning Process
Handling Missing Values:
Missing values in the Total_Sales column are filled using the formula:
Total_Sales = Quantity × Price
Removing Duplicate Records:
Duplicates are removed to ensure accurate analysis (if any exist).
________________________________________


8. Data Analysis Performed
Statistics Calculated for Numerical Columns:
•	Average Quantity, Price, Total_Sales
•	Highest Quantity, Price, Total_Sales
•	Lowest Quantity, Price, Total_Sales
________________________________________ 
10. Testing and Validation
Validation Steps:
•	Verified missing values were correctly filled in Total_Sales
•	Confirmed statistical calculations (average, max, min) were accurate

Test Case Example:
•	Missing value in Total_Sales.
total_revenue = df['Total_Sales'].sum()
print(total_revenue)
•	Automatically calculated Total_Sales using Quantity × Price
df['Total_Sales'] = df['Total_Sales'].fillna(df['Quantity'] * df['Price'])
print(df['Total_Sales'].isnull().sum())  # Should be 0
________________________________________
11. Visual Documentation
•	First few rows of the dataset
•	Output of dataset information
•	Missing values check
•	Statistical analysis of numerical columns
________________________________________
12. Conclusion
This project demonstrates how Python and Pandas can be used for basic sales data analysis. By loading, cleaning, and analysing the dataset, key metrics such as average, highest, and lowest sales values were calculated, and a clean dataset was saved for further use.



