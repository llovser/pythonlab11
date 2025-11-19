import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('comptagevelo2010.csv')


print("Перші 5 рядків даних:")
print(df.head())
print()

print("Інформація про датафрейм:")
print("Кількість рядків і стовпців:", df.shape)
print("Назви стовпців:", df.columns.tolist())
print("Типи даних:")
print(df.dtypes)
print()

print("Описова статистика:")
print(df.describe())
print()

df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')
df['Month'] = df['Date'].dt.month
df = df.drop(df.columns[1], axis=1)
df = df.fillna(0)


bike_columns = [col for col in df.columns if col not in ['Date', 'Month']]


total_all = df[bike_columns].sum().sum()
print(f"1. Загальна кількість велосипедистів: {total_all:,}")
print()

print("2. Кількість велосипедистів по велодоріжках:")
for path in bike_columns:
    total = df[path].sum()
    print(f"   {path}: {total:,}")
print()

selected_paths = ['Berri1', 'Maisonneuve_1', 'Maisonneuve_2']
month_names = ['Січень', 'Лютий', 'Березень', 'Квітень', 'Травень', 'Червень',
               'Липень', 'Серпень', 'Вересень', 'Жовтень', 'Листопад', 'Грудень']

print("3. Найпопулярніші місяці:")
for path in selected_paths:
    monthly_totals = df.groupby('Month')[path].sum()
    best_month = monthly_totals.idxmax()
    print(f"   {path}: {month_names[best_month-1]} ({monthly_totals[best_month]:,})")
print()

monthly_data = df.groupby('Month')['Berri1'].sum()

plt.figure(figsize=(12, 6))
plt.plot(monthly_data.index, monthly_data.values, marker='o', linewidth=2, markersize=6, color='blue')
plt.fill_between(monthly_data.index, monthly_data.values, alpha=0.3, color='lightblue')

plt.title('Завантаженість велодоріжки Berri1 по місяцях (2010)', fontsize=14, fontweight='bold')
plt.xlabel('Місяць', fontsize=12)
plt.ylabel('Кількість велосипедистів', fontsize=12)

month_names_short = ['Січ', 'Лют', 'Бер', 'Кві', 'Тра', 'Чер',
                    'Лип', 'Сер', 'Вер', 'Жов', 'Лис', 'Гру']
plt.xticks(range(1, 13), month_names_short)
plt.grid(True, alpha=0.3)

for i, value in enumerate(monthly_data.values):
    plt.text(i + 1, value + 1000, f'{value:,.0f}',
             ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show()