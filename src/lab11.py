from pathlib import Path
import pandas as pd

# Завдання для всіх варіантів
# 1. Завантажити дані з файлу data/sales_data.csv у DataFrame.
# 2. Вивести перші 5 рядків DataFrame, отримати загальну інформацію про нього та статистичні характеристики числових стовпців.

# Налаштування виведення для зручного читання таблиць у консолі
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# 1. Завантаження даних
data_path = Path(__file__).resolve().parent.parent / 'data' / 'sales_data.csv'
df = pd.read_csv(data_path, parse_dates=['date'])

# 2. Первинний аналіз даних
print("Перші 5 рядків:")
print(df.head())
print("\nЗагальна інформація:")
df.info()
print("\nСтатистичні характеристики:")
print(df.describe())


# Подальший код для вашого варіанту (Варіант 9)

# 1. Фільтрація даних: вибрати рядки, де order_id є парним числом
filtered_df = df[df['order_id'] % 2 == 0]
print("\n1. Відфільтровані дані (парні order_id):")
print(filtered_df)

# 2. Сортування даних за store_id та product_id у порядку зростання
sorted_df = df.sort_values(by=['store_id', 'product_id'], ascending=[True, True])
print("\n2. Відсортовані дані (за store_id та product_id за зростанням):")
print(sorted_df)

# 3. Групування даних за date та обчислення кількості замовлень (order_id),
# в яких було продано більше одного унікального товару (product_id)
order_product_counts = df.groupby(['date', 'order_id'])['product_id'].nunique()
grouped_df = (
    order_product_counts.gt(1)
    .groupby(level='date')
    .sum()
    .astype(int)
    .reset_index(name='orders_with_multiple_products')
)
print("\n3. Кількість замовлень за датою з більш ніж одним унікальним товаром:")
print(grouped_df)

# 4. Додавання стовпця avg_price із середньою ціною товару (product_id) по всьому DataFrame
df['avg_price'] = df.groupby('product_id')['price'].transform('mean')
print("\n4. Дані з новим стовпцем avg_price (перші 10 рядків):")
print(df.head(10))

# 5. Видалення стовпців date та order_id
df_after_drop = df.drop(columns=['date', 'order_id'])
print("\n5. Дані після видалення стовпців date та order_id (перші 10 рядків):")
print(df_after_drop.head(10))

# 6. Заповнення пропущених значень у price лінійною інтерполяцією
missing_indices = df[df['price'].isna()].index
print("\n6. Пропущені значення в 'price' до інтерполяції:")
print(df.loc[missing_indices, ['order_id', 'product_id', 'price']])

df['price'] = df['price'].interpolate(method='linear')
print("\nЗначення 'price' у цих рядках після лінійної інтерполяції:")
print(df.loc[missing_indices, ['order_id', 'product_id', 'price']])
print(f"Кількість пропусків у 'price' після інтерполяції: {df['price'].isna().sum()}")

# 7. Створення зведеної таблиці:
# рядки — store_id, стовпці — product_id, комірки — кількість замовлень
pivot_table = df.pivot_table(
    values='order_id',
    index='store_id',
    columns='product_id',
    aggfunc='nunique',
    fill_value=0,
)
print("\n7. Зведена таблиця (кількість замовлень за store_id та product_id):")
print(pivot_table)
