# Sales and Orders Data Analysis Project

This repository contains data analysis scripts for exploring sales and customer order datasets. The primary goal is to derive actionable business insights through statistical analysis and data manipulation.

---

## 📝 Project Overview

This project focuses on analyzing two distinct datasets: a coffee sales report and a general e-commerce orders dataset. The analysis aims to answer specific business questions, such as understanding customer behavior, evaluating regional performance, and testing business-related hypotheses.

The key analysis performed is a **hypothesis test** on the e-commerce orders data to determine if there is a statistically significant difference in product return rates between the company's North and South regions.

---

## 📊 Datasets Used

* `orders_dataset.csv`: Contains detailed records of customer orders, including region, product category, and a flag indicating if the item was returned.
* `Coffe_sales.csv`: Contains data related to coffee sales (this dataset is available for further analysis).

---

## 🔬 Key Analysis: Regional Return Rate Hypothesis Test

The company suspected that the product return rate in the **North region** was higher than in the **South region**. A two-proportion Z-test was conducted to verify this claim.

### Hypotheses

* **Null Hypothesis ($H_0$):** The return rate in the North region is less than or equal to the return rate in the South region.
* **Alternative Hypothesis ($H_1$):** The return rate in the North region is significantly higher than the return rate in the South region.

### Results

* **North Region Return Rate:** 10.44%
* **South Region Return Rate:** 9.96%
* **P-value:** 0.4307

**Conclusion:** With a p-value of 0.4307 (which is much greater than the standard significance level of 0.05), we **fail to reject the null hypothesis**. This means there is **no statistically significant evidence** to conclude that the return rate in the North region is higher than in the South. The small difference observed is likely due to random chance.

---

## 🛠️ Technologies Used

* **Language:** Python
* **Libraries:**
    * **pandas:** For data manipulation and analysis.
    * **statsmodels:** For performing the statistical hypothesis test (two-proportion Z-test).

---

## 🚀 How to Run the Analysis

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    cd your-repository-name
    ```

2.  **Ensure you have the required libraries installed:**
    ```bash
    pip install pandas statsmodels
    ```

3.  **Run the Python script:**
    Save the following code as a Python file (e.g., `analyze_returns.py`) in the same directory as your `orders_dataset.csv` and execute it.

    ```python
    # analyze_returns.py
    import pandas as pd
    from statsmodels.stats.proportion import proportions_ztest

    try:
        d = pd.read_csv("orders_dataset.csv")
        
        n = d[d['region'] == 'North']
        s = d[d['region'] == 'South']
        
        a = n['return_flag'].sum()
        b = s['return_flag'].sum()
        
        c = len(n)
        e = len(s)
        
        f, p = proportions_ztest([a, b], [c, e], alternative='larger')

        print("--- Regional Return Rate Analysis ---")
        print(f"North Region Return Rate: {a/c:.2%}")
        print(f"South Region Return Rate: {b/e:.2%}")
        print("-" * 35)
        print(f"Z-statistic: {f:.4f}")
        print(f"P-value: {p:.4f}")
        print("-" * 35)

        if p < 0.05:
            print("Conclusion: Reject Null Hypothesis.")
            print("The return rate in the North region is significantly higher.")
        else:
            print("Conclusion: Fail to Reject Null Hypothesis.")
            print("There is no significant difference in return rates between the regions.")

    except FileNotFoundError:
        print("Error: 'orders_dataset.csv' not found. Make sure the file is in the correct directory.")

    ```

---

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for more details.
