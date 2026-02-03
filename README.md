# Employee Attrition Analysis

A data analysis project exploring factors that influence employee turnover using SQL queries (via Pandas) and Python visualizations.

## 📊 Project Overview

This project analyzes employee attrition data from IBM HR Analytics to identify patterns and factors that contribute to employee turnover. The analysis combines my background in psychology with data analysis skills to provide HR-focused insights.

## 🎯 Key Findings

- **Attrition Rate:** 16.12% of employees left the company
- **Age Factor:** Employees who leave are younger on average (33 vs 37 years)
- **Salary Impact:** Those who left earned significantly less ($4,787 vs $6,832 monthly)
- **Department Analysis:** Research & Development had the highest attrition (133 employees)
- **Overtime Effect:** Employees working overtime show higher attrition rates

## 🛠️ Technologies Used

- **Python 3.13**
- **Pandas** - Data manipulation and SQL-style queries
- **Matplotlib** - Data visualization
- **Seaborn** - Enhanced visualizations

## 📁 Project Structure
```
hr-attrition-analysis/
│
├── analisis_rotacion.py          # Main analysis script
├── WA_Fn-UseC_-HR-Employee-Attrition.csv  # Dataset
├── chart_1_attrition.png         # Attrition distribution
├── chart_2_age.png                # Age analysis
├── chart_3_department.png         # Department breakdown
├── chart_4_salary.png             # Salary comparison
├── chart_5_overtime.png           # Overtime impact
└── README.md                      # This file
```

## 🚀 How to Run

1. Clone this repository
```bash
git clone https://github.com/SusiQ93/hr-attrition-analysis.git
cd hr-attrition-analysis
```

2. Install required packages
```bash
pip install pandas matplotlib seaborn
```

3. Run the analysis
```bash
python analisis_rotacion.py
```

## 📈 Visualizations

### Attrition Distribution
![Attrition Distribution](chart_1_attrition.png)

### Average Age by Attrition Status
![Age Analysis](chart_2_age.png)

### Attrition by Department
![Department Analysis](chart_3_department.png)

### Average Monthly Income
![Salary Comparison](chart_4_salary.png)

### Overtime Impact
![Overtime Analysis](chart_5_overtime.png)

## 💡 Insights for HR Teams

Based on the analysis, HR teams should consider:

1. **Retention Programs for Younger Employees:** Target employees in their early 30s with career development opportunities
2. **Salary Review:** Competitive compensation can significantly reduce attrition
3. **Department-Specific Strategies:** R&D requires focused retention efforts
4. **Work-Life Balance:** Address overtime policies to improve retention

## 📚 Dataset

- **Source:** [IBM HR Analytics Employee Attrition Dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Size:** 1,470 employees
- **Features:** 35 variables including demographics, job satisfaction, and compensation

## 👤 About Me

I'm a psychologist transitioning into People Analytics and HR Tech. This project combines my understanding of human behavior with data analysis skills (SQL, Python) to derive actionable insights for HR teams.

**Connect with me:**
- LinkedIn: [linkedin.com/in/psic-susana-dávila-07b0b2300](https://linkedin.com/in/psic-susana-dávila-07b0b2300)
- Email: susi93mtz@gmail.com

## 📝 License

This project is open source and available for educational purposes.