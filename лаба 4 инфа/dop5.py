import plotly.express as px
import numpy as np
import pandas as pd

import timeit
def func_1():
    for i in range(100):
        import mainlab4

# Измеряем время выполнения функции
time_taken = timeit.timeit(lambda: func_1(), number=100) # number - количество повторений
print(f"Время выполнения: {time_taken} секунд")

# Сохраняем время выполнения в список
times = []
for _ in range(100): # количество измерений
    time_taken = timeit.timeit(lambda: func_1(), number=1)
    times.append(time_taken)


# Вычисление ECDF для каждого кода
x_a, y_a = px.ecdf(times)
#x_b, y_b = px.ecdf(code_b_times)
#x_c, y_c = px.ecdf(code_c_times)

# Создание DataFrame для Plotly Express
data = pd.DataFrame({
    'Время выполнения': np.concatenate((x_a)),
    'ECDF': np.concatenate((y_a)),
})

# Построение графика
fig = px.line(data, x='Время выполнения', y='ECDF', color='Код',
              title='Эмпирическая функция распределения времени выполнения кодов')
fig.show()