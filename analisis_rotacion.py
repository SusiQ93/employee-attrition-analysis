# Importar librerías necesarias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración para que las gráficas se vean bien
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Cargar el dataset
df = pd.read_csv('WA_Fn-UseC_-HR-Employee-Attrition.csv')

# Ver las primeras filas para entender los datos
print("=" * 50)
print("PRIMERAS 5 FILAS DEL DATASET:")
print("=" * 50)
print(df.head())

# Ver información general del dataset
print("\n" + "=" * 50)
print("INFORMACIÓN GENERAL:")
print("=" * 50)
print(df.info())

# ============================================
# ANÁLISIS 1: ¿Cuántos empleados renunciaron?
# ============================================
print("\n" + "=" * 50)
print("TASA DE ROTACIÓN:")
print("=" * 50)

# Query estilo SQL: COUNT y GROUP BY
rotacion = df['Attrition'].value_counts()
print(rotacion)

tasa_rotacion = (rotacion['Yes'] / len(df)) * 100
print(f"\nTasa de rotación: {tasa_rotacion:.2f}%")

# ============================================
# ANÁLISIS 2: ¿Qué edad tienen los que renuncian?
# ============================================
print("\n" + "=" * 50)
print("EDAD PROMEDIO:")
print("=" * 50)

# Query estilo SQL: SELECT AVG(Age) GROUP BY Attrition
edad_promedio = df.groupby('Attrition')['Age'].mean()
print(edad_promedio)

# ============================================
# ANÁLISIS 3: ¿Qué departamento tiene más rotación?
# ============================================
print("\n" + "=" * 50)
print("ROTACIÓN POR DEPARTAMENTO:")
print("=" * 50)

# Query estilo SQL: SELECT Department, COUNT(*) WHERE Attrition = 'Yes' GROUP BY Department
rotacion_depto = df[df['Attrition'] == 'Yes'].groupby('Department').size()
print(rotacion_depto)

# ============================================
# ANÁLISIS 4: ¿El salario influye?
# ============================================
print("\n" + "=" * 50)
print("SALARIO PROMEDIO:")
print("=" * 50)

# Query estilo SQL: SELECT AVG(MonthlyIncome) GROUP BY Attrition
salario_promedio = df.groupby('Attrition')['MonthlyIncome'].mean()
print(salario_promedio)

# ============================================
# ANÁLISIS 5: ¿El overtime afecta?
# ============================================
print("\n" + "=" * 50)
print("ROTACIÓN Y HORAS EXTRA:")
print("=" * 50)

# Query estilo SQL: Crosstab
overtime_rotacion = pd.crosstab(df['OverTime'], df['Attrition'])
print(overtime_rotacion)

# ============================================
# VISUALIZATIONS
# ============================================

# Chart 1: Attrition Rate
plt.figure(figsize=(8, 5))
df['Attrition'].value_counts().plot(kind='bar', color=['#2ecc71', '#e74c3c'])
plt.title('Employee Attrition Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Attrition', fontsize=12)
plt.ylabel('Number of Employees', fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('chart_1_attrition.png', dpi=300, bbox_inches='tight')
print("\n✅ Chart 1 saved: chart_1_attrition.png")

# Chart 2: Average Age
plt.figure(figsize=(8, 5))
edad_promedio.plot(kind='bar', color=['#3498db', '#e67e22'])
plt.title('Average Age by Attrition Status', fontsize=16, fontweight='bold')
plt.xlabel('Attrition', fontsize=12)
plt.ylabel('Average Age', fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('chart_2_age.png', dpi=300, bbox_inches='tight')
print("✅ Chart 2 saved: chart_2_age.png")

# Chart 3: Attrition by Department
plt.figure(figsize=(10, 5))
rotacion_depto.plot(kind='bar', color='#9b59b6')
plt.title('Attrition by Department', fontsize=16, fontweight='bold')
plt.xlabel('Department', fontsize=12)
plt.ylabel('Employees Who Left', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart_3_department.png', dpi=300, bbox_inches='tight')
print("✅ Chart 3 saved: chart_3_department.png")

# Chart 4: Average Salary
plt.figure(figsize=(8, 5))
salario_promedio.plot(kind='bar', color=['#1abc9c', '#e74c3c'])
plt.title('Average Monthly Income by Attrition Status', fontsize=16, fontweight='bold')
plt.xlabel('Attrition', fontsize=12)
plt.ylabel('Average Monthly Income ($)', fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('chart_4_salary.png', dpi=300, bbox_inches='tight')
print("✅ Chart 4 saved: chart_4_salary.png")

# Chart 5: Overtime and Attrition
plt.figure(figsize=(10, 6))
overtime_rotacion.plot(kind='bar', stacked=False, color=['#2ecc71', '#e74c3c'])
plt.title('Relationship between Overtime and Attrition', fontsize=16, fontweight='bold')
plt.xlabel('Overtime', fontsize=12)
plt.ylabel('Number of Employees', fontsize=12)
plt.legend(['Stayed', 'Left'])
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('chart_5_overtime.png', dpi=300, bbox_inches='tight')
print("✅ Chart 5 saved: chart_5_overtime.png")

print("\n" + "=" * 50)
print("✅ ANALYSIS COMPLETE - All charts saved")
print("=" * 50)