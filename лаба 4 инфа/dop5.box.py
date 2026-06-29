import plotly.graph_objects as go
import time

def measure_execution_time(func,n):
	start_time = time.perf_counter()
	func(n)
	end_time = time.perf_counter()
	return end_time - start_time

def my_function(n):
  for i in range(n):
      import mainlab4
def my_function1(n):
  for i in range(n):
      import dop1
def my_function2(n):
  for i in range(n):
      import dop2
def my_function3(n):
  for i in range(n):
      import dop3


execution_times_main = []
execution_times_dop1 = []
execution_times_dop2 = []
execution_times_dop3 = []
for n in [1,100,1000,10000]:
  exec_time_1 = measure_execution_time(my_function, n)
  exec_time_2 = measure_execution_time(my_function1, n)
  exec_time_3 = measure_execution_time(my_function2, n)
  exec_time_4 = measure_execution_time(my_function3, n)
  execution_times_main.append(exec_time_1)
  execution_times_dop1.append(exec_time_2)
  execution_times_dop2.append(exec_time_3)
  execution_times_dop3.append(exec_time_4)
data = [execution_times_main,execution_times_dop1,execution_times_dop2,execution_times_dop3] 

fig = go.Figure()

fig.add_trace(go.Box(y=execution_times_main, name='main'))
fig.add_trace(go.Box(y=execution_times_dop1, name='dop1'))
fig.add_trace(go.Box(y=execution_times_dop2, name='dop2'))
fig.add_trace(go.Box(y=execution_times_dop3, name='dop3'))

fig.update_layout(
    title='Сравнение производительности',
    yaxis_title='Время выполнения (секунды)',
    xaxis_title='имя файла',
)

fig.show()