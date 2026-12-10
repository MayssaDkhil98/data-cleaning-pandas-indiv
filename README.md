# Shark Attacks – Data Cleaning and Analysis

## 1. Project Overview

This project focuses on cleaning, standardising and exploring a historical shark attacks dataset using Python and Pandas.

The main objective is to investigate data quality issues before conducting further analysis. This includes identifying missing values, removing unnecessary columns, standardising categorical information and examining potentially inconsistent records.

The project uses a Jupyter Notebook to document the data cleaning process and exploratory analysis step by step.

## 2. Objectives

The main objectives are to:

- Load and explore the original shark attacks dataset.
- Understand the structure, dimensions and data types of the dataset.
- Identify missing values across columns.
- Remove unnecessary columns.
- Standardise column names.
- Investigate inconsistencies in country names.
- Explore missing and inconsistent shark species descriptions.
- Examine the relationship between species information and attack classifications.
- Prepare the dataset for further analysis.

## 3. Dataset

The project uses the Excel dataset:

`Shark_atacks_file (2).xls`

The original dataset contains **7,125 records and 23 columns**.

The dataset includes information such as:

| Column | Description |
|---|---|
| Date | Date of the reported incident |
| Year | Year of the incident |
| Type | Classification of the incident |
| Country | Country where the incident occurred |
| State | State or region |
| Location | Specific incident location |
| Activity | Activity being performed |
| Name | Name of the person involved |
| Sex | Recorded sex |
| Age | Recorded age |
| Injury | Description of the injury |
| Fatal Y/N | Fatality indicator |
| Time | Time of the incident |
| Species | Shark species or description |
| Source | Source of the incident information |

The dataset contains missing values, inconsistent categorical entries and records requiring further investigation.

## 4. Tools and Technologies

The project uses:

- **Python** – Programming language.
- **Pandas** – Data manipulation and cleaning.
- **Jupyter Notebook** – Interactive development and documentation.
- **xlrd** – Reading the Excel `.xls` file.
- **Anaconda** – Python environment and package management.

## 5. Data Cleaning Process

The notebook follows a step-by-step data preparation process.

### 5.1 Initial Data Exploration

The dataset is loaded into a Pandas DataFrame.

Initial exploration includes:

- Checking the dataset dimensions.
- Inspecting column names.
- Reviewing data types.
- Identifying missing values in each column.

The original dataset contains 7,125 rows and 23 columns.

### 5.2 Removing Unnecessary Columns

The following columns are removed because they are not required for the current analysis:

- `pdf`
- `href formula`
- `href`
- `Case Number`
- `Case Number.1`
- `original order`
- `Unnamed: 21`
- `Unnamed: 22`

This reduces the dataset from 23 to 15 columns.

### 5.3 Removing Empty Rows

Rows containing no information are removed using Pandas `dropna()`.

### 5.4 Standardising Column Names

Column names are standardised by:

- Removing leading and trailing whitespace.
- Converting names to lowercase.
- Replacing spaces with underscores.
- Replacing slashes with underscores.

The `fatal_y_n` column is renamed to `fatal`.

This makes column names more consistent and easier to use in Python.

### 5.5 Country Investigation

The country column is inspected to identify inconsistent capitalisation and missing values.

A new column, `country_clean`, is created by:

- Removing leading and trailing whitespace.
- Converting country names to uppercase.

The original `country` column is preserved to allow comparison with the cleaned values.

After standardisation, the most frequently recorded countries include:

| Country | Records |
|---|---:|
| USA | 2,597 |
| Australia | 1,538 |
| South Africa | 599 |
| Bahamas | 146 |
| New Zealand | 146 |
| Papua New Guinea | 136 |
| Brazil | 125 |
| Mexico | 107 |
| Italy | 72 |
| Fiji | 71 |

These counts reflect the standardised country values.

### 5.6 Species Investigation

The species column is explored to identify missing information and inconsistent descriptions.

The initial exploration identifies:

- 3,131 missing species values.
- Entries describing shark species.
- Entries containing approximate shark sizes.
- Records where shark involvement was not confirmed.
- Invalid or questionable classifications.

Rather than automatically replacing or deleting these values, the notebook investigates their meaning before making further cleaning decisions.

### 5.7 Relationship Between Species and Attack Type

The notebook investigates records where the species description indicates that shark involvement was not confirmed.

These records are compared against the `type` column.

The investigation shows that most of these records are classified as `Invalid`, while a smaller number are classified as `Unprovoked`, `Questionable` or `Sea Disaster`.

A further inspection of records classified as `Unprovoked` is performed to review their dates, countries, activities, injuries and sources.

This helps identify potentially inconsistent records and supports more informed data cleaning decisions.

## 6. Python Concepts Applied

The project applies several fundamental Python and Pandas concepts:

- Importing libraries.
- Loading Excel files into DataFrames.
- Inspecting DataFrame dimensions and data types.
- Identifying missing values with `isna()`.
- Removing columns with `drop()`.
- Removing empty rows with `dropna()`.
- Standardising column names using string methods.
- Creating new columns.
- Exploring categorical variables using `value_counts()`.
- Filtering records using conditional statements.
- Comparing original and cleaned values.
- Investigating data inconsistencies using DataFrame indexing.

## 7. Project Structure

```text
Project 2/
│
├── Project 2.ipynb
├── Shark_atacks_file (2).xls
└── README.md
```

The Jupyter Notebook contains the data loading, cleaning and exploratory analysis steps, while the Excel file contains the original dataset.

## 8. How to Run the Project

### Step 1: Install the required libraries

```python
%pip install pandas xlrd
```

### Step 2: Import Pandas

```python
import pandas as pd
```

### Step 3: Load the dataset

```python
df = pd.read_excel("Shark_atacks_file (2).xls")
```

Make sure the Excel file is located in the same directory as the notebook, or update the file path accordingly.

### Step 4: Run the notebook

Open `Project 2.ipynb` in Jupyter Notebook or VS Code and execute the cells sequentially.

## 9. Limitations and Considerations

Several data quality limitations have been identified:

- Many records contain missing values, particularly in the species, age and time columns.
- Country names contain inconsistent formatting.
- Some species descriptions indicate that shark involvement was not confirmed.
- Some incident classifications may require further verification.
- Historical records may vary in completeness and reliability.

The project therefore prioritises investigation and standardisation rather than making assumptions about incomplete records.

## 10. Future Work

Potential next steps include:

1. Further standardising country names and categorical values.
2. Investigating inconsistent incident classifications.
3. Reviewing missing and questionable species descriptions.
4. Cleaning additional columns such as age, fatality and activity.
5. Conducting exploratory data analysis.
6. Creating visualisations to identify patterns in the dataset.

## 11. Conclusion

This project establishes an initial data cleaning workflow for the shark attacks dataset.

By exploring missing values, standardising country information and investigating inconsistencies between species descriptions and incident classifications, the project aims to improve data quality and prepare the dataset for more reliable exploratory analysis.

The notebook demonstrates how Python and Pandas can be used to investigate real-world datasets and make informed data preparation decisions.
