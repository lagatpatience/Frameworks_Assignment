
---

## 🔍 Summary of Work Done

### ✅ 1. Data Loading & Exploration
- Loaded `metadata.csv` into a Pandas DataFrame
- Checked data types, null values, and basic stats

### ✅ 2. Data Cleaning
- Dropped columns with over 80% missing data
- Converted `publish_time` to datetime
- Extracted `publish_year` for filtering
- Created `abstract_word_count` column

### ✅ 3. Analysis
- Counted number of publications per year
- Identified top 10 journals publishing COVID-19 research
- Found most common words in paper titles

### ✅ 4. Visualizations
- **Line chart**: Publications per year
- **Bar chart**: Top 10 journals
- **Word cloud**: Most frequent title keywords

### ✅ 5. Streamlit App
Built an interactive dashboard using Streamlit, allowing users to:
- Filter data by publication year
- View visualizations
- Explore a sample of the dataset

---

## 📊 Sample Visualizations

- *(Screenshots can be added in a folder like `images/` if needed)*

---

## 🧠 Key Insights

- Research output peaked between 2020 and 2021
- Most papers were published in journals like *The Lancet*, *BMJ*, and *Nature*
- Common title terms: COVID, virus, health, patients, pandemic

---

## 🛠️ Tools & Libraries Used

- **Python**
- **Pandas** – data analysis
- **Matplotlib & Seaborn** – visualization
- **WordCloud** – word cloud generation
- **Streamlit** – interactive web app

---

## 🤔 Challenges Faced

- Dealing with missing or inconsistent data
- Cleaning and converting date fields
- Handling large metadata files
- Designing a clean and responsive Streamlit UI

---

## 📘 What I Learned

- How to clean and prepare real-world scientific metadata
- How to build a working Streamlit dashboard
- Better understanding of publication trends during the COVID-19 pandemic

---

## 🚀 How to Run the Project

1. Download the project folder
2. Ensure `metadata_cleaned.csv` is present
3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Run the Streamlit app:
    ```bash
    streamlit run app.py
    ```

---

## 📎 Acknowledgements

- **CORD-19 Dataset** by Semantic Scholar / Allen Institute for AI  
  [https://www.semanticscholar.org/cord19](https://www.semanticscholar.org/cord19)

---

*Thank you*
