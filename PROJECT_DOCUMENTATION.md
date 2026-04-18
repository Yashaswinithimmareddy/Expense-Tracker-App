# Expense Tracker App using Data Science - Complete Master Guide

This document contains everything requested to build, explain, and present this project perfectly for interviews and GitHub.

---

## 1️⃣ PROJECT EXPLANATION

### Simple Explanation
An Expense Tracker is a tool that helps you see exactly where your money is going. Instead of just looking at a bank balance, this app tells you "You spent $200 on Food this month," helping you make better financial choices.

### Technical Explanation
This project is an end-to-end Data Science pipeline. It generates structured synthetic transactional data, applies statistical imputation to handle missing columns, performs Exploratory Data Analysis (EDA) grouping by temporal sets and categories, and uses Streamlit to render interactive data visualizations dynamically.

### Real-world Use Cases:
- **Personal Finance Tracking**: Individuals seeing where their salary goes.
- **Business Expense Monitoring**: Companies tracking employee travel/reimbursements.
- **Budgeting & Cost Control**: Finding areas of overspending (e.g., too much on Entertainment).
- **Financial Planning**: Predicting future expenses based on historical trends.

### Workflow:
`Data Input (CSV/Script)  →  Storage (Pandas DF)  →  Analysis (Data Cleaning & Imputation)  →  Visualization (Matplotlib/Streamlit)  →  Insights  →  Decision-Making`

---

## 2️⃣ TECH STACK OPTIONS

**Option A (Easy)**: Python + Pandas + Jupyter Notebook (Simple static graphs).
**Option B (Intermediate/Chosen)**: Python + Pandas + **Streamlit** (Interactive web app, highly professional, best for students).
**Option C (Advanced)**: Node.js + React Front-end + PostgreSQL + Python FastAPI. (Too difficult to set up just for a Data Science portfolio).

**Decision**: We used **Option B** because Streamlit is python-native, looks modern and professional out of the box, and proves you can deploy machine-learning or data-science code into a usable product.

---

## 3️⃣ PROJECT ARCHITECTURE

**Text-based Architecture Diagram:**
```
[ Synthetic Data Engine (Numpy/Pandas) ]
                   |
                   v
          [ data/expenses.csv ]
                   |
                   v
[ Streamlit App Processor (app.py) ]
  - Loads Data
  - Cleans NaN values (Median Imputation)
  - Engineers Features (Month, Day extract)
                   |
                   v
[ Interactive Dashboard UI ]
  - KPIs (Total Spend, Avg)
  - Time-Series Line Charts
  - Categorical Pie Charts
```

---

## 4️⃣ IMPLEMENTATION PLAN (PHASE-WISE)

- **Phase 1: Setup**: Create virtual environment and install `streamlit`, `pandas`.
- **Phase 2: Data creation/input**: Run `src/data_generator.py` to get 1000 records of synthetic expenses.
- **Phase 3: Cleaning**: `app.py` handles missing values in `Amount_USD` using `fillna(median)`.
- **Phase 4: EDA**: Filtering by categories and methods. 
- **Phase 5: Feature engineering**: Extracting `Month` and `DayOfWeek` from raw datetime strings.
- **Phase 6: Analysis**: Calculating KPIs (Total Spent, Most expensive category).
- **Phase 7: Visualization**: Building the Pyplot Pie chart and Streamlit Bar/Line charts.
- **Phase 8: Insights**: Automated metrics identifying potential overspending.
- **Phase 9: GitHub upload**: Committing structure as shown in Section 10.

---

## 5️⃣ FOLDER STRUCTURE

```
Expense-Tracker-App/
│
├── data/               # Holds the generated database (expenses.csv)
├── notebooks/          # (Optional) For random scratchpad testing
├── src/
│   ├── data_generator.py  # Script generating synthetic data
│   └── app.py             # Streamlit dashboard script
├── outputs/            # Save any generated CSV reports here
├── images/             # Upload your screenshots here for README
├── README.md           # Quick breakdown of the repo
├── PROJECT_DOCUMENTATION.md # This master guide
├── requirements.txt    # List of libraries
└── main.py             # Global execution script (runs generator & streamlit)
```

---

## 6️⃣ INSTALLATION GUIDE

### Windows & Mac Setup
1. **Open Terminal / Command Prompt**.
2. **Clone repo**: `git clone <repo-link>`
3. **Navigate**: `cd Expense-Tracker-App`
4. **Create Virtual Env**:
   - Win: `python -m venv venv`
   - Mac: `python3 -m venv venv`
5. **Activate Env**:
   - Win: `venv\Scripts\activate`
   - Mac: `source venv/bin/activate`
6. **Install Libs**: `pip install -r requirements.txt`

---

## 7️⃣ FULL PROJECT CODE
*(See `src/data_generator.py`, `src/app.py`, and `main.py` files in your directory for fully commented, complete source code).*

---

## 8️⃣ VIRTUAL SIMULATION

**How expenses are generated:** We built an algorithm using probabilities. Rent happens less often but costs more. Coffee (Food) happens frequently but costs little. We intentionally set 2% of data to `NaN` (Missing) to prove you know how to clean data.

**Simulation Steps:**
1. Running `main.py` detects missing `data/expenses.csv`.
2. It calls `data_generator.py` to create the mock 12-month data.
3. Automatically opens Streamlit.
4. The dashboard script `app.py` detects the NaNs and fixes them.
5. You view the final output.

**What Proof to Save:**
- Screenshot of the terminal when `data_generator.py` shows it fixed missing rows.
- Screenshot of the Streamlit dashboard on your localhost.
- Screenshot of the Pie Chart generated.

---

## 9️⃣ HOW TO RUN PROJECT

Simply execute:
```bash
python main.py
```
*(If `main.py` is not used, you can run `python src/data_generator.py` natively, followed by `streamlit run src/app.py`)*.

---

## 🔟 GITHUB UPLOAD STEPS

1. Go to Github.com, click **New Repository**.
2. Name it: `Expense-Tracker-Data-Science`
3. Description: *End-to-End Expense Tracking Dashboard using Pandas and Streamlit with Data Imputation.*
4. In terminal:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Complete Expense Tracker App"
   git branch -M main
   git remote add origin https://github.com/yourusername/Expense-Tracker-Data-Science.git
   git push -u origin main
   ```
**Tags to use**: `data-science`, `financial-analysis`, `python`, `streamlit`, `pandas`

---

## 1️⃣1️⃣ README.md
*(A perfectly structured README.md has been placed in your project root!).*

---

## 1️⃣2️⃣ PROOF BUILDING STRATEGY

- **Day 1**: Commit the `data_generator.py` script. Message: *"feat: implemented synthetic data generation engine"*.
- **Day 2**: Commit data cleaning logic in `app.py`. Message: *"feat: added median imputation for missing data"*.
- **Day 3**: Commit Streamlit base UI. Message: *"feat: built base UI and KPIs"*.
- **Day 4**: Commit Visualizations. Message: *"feat: added matplotlib and native charts"*.
- **Day 5**: Push README and final cleanup. Take screenshots.

---

## 1️⃣3️⃣ SCREENSHOTS / OUTPUTS
**What you MUST capture for your portfolio:**
1. **The Dataset Preview**: Take a screenshot of the `Data Cleaning Log` table in the app.
2. **Category-wise Spending**: Capture the stunning Multi-colored Pie chart.
3. **Monthly Trends**: Capture the line graph showing peaks (usually Nov/Dec).
4. **Final Dashboard**: Zoom out slightly (`Ctrl -`) and take a full page screenshot.

---

## 1️⃣4️⃣ INTERVIEW PREPARATION

**Q1: Why did you use Pandas for this project?**
**Answer**: Pandas allows vectorization and grouping operations extremely fast. Instead of looping through thousands of rows, `df.groupby()` aggregates categories instantly.

**Q2: How did you handle missing data?**
**Answer**: I designed `data_generator.py` to simulate missing transactions. In `app.py`, I grouped the data by `Category` and replaced `NaN` values with the median of that specific category, which is statistically more accurate than the overall mean.

**Q3: What makes Streamlit a good choice for data apps?**
**Answer**: Streamlit allows rapid prototyping. It converts Python dataframes into web-native interactive tables and charts without needing to write HTML/CSS/JS.

**Q4: How would you scale this to 10 million transactions?**
**Answer**: I would replace Pandas with PySpark or Dask for parallel distributed processing, and load the data into a Postgres or Snowflake database instead of a CSV.

**Q5: What feature engineering did you do?**
**Answer**: I converted raw Date strings into Datetime objects, then extracted `Month` and `DayOfWeek` to allow temporal (time-based) aggregations.

*(HR Explanation for this project)*: "I built this to demonstrate my ability to take raw, messy data, clean it, and turn it into actionable business insights through a visually appealing medium. It replicates exactly what a Business Analyst does."

---

## 1️⃣5️⃣ FUTURE IMPROVEMENTS

- **Real-Time Tracking**: Implementing a Plaid API integration to pull real bank data.
- **AI-based Spending Prediction**: Using a Scikit-Learn Time Series model (like ARIMA) to predict next month's spending.
- **Budgeting Alerts**: A feature where if current monthly spend is > 90% of budget, Streamlit shows a red warning banner.
- **Mobile App**: Wrapping the web app with React Native for iOS/Android distribution.

---

## 1️⃣6️⃣ TROUBLESHOOTING

- **Error: `streamlit: command not found`**
  - **Solution**: You forgot to install requirements. Run `pip install streamlit`.
- **Error: `FileNotFoundError: expenses.csv`**
  - **Solution**: You ran `app.py` directly without generating data. Run `main.py` instead or `python src/data_generator.py`.
- **Error: Streamlit UI looks broken/white on white**
  - **Solution**: Click the top right 3 dots in Streamlit -> Settings -> Theme -> Select "Light" or "Dark" properly depending on your PC theme.
