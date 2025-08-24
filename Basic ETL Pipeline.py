import pandas as pd
import requests
import sqlite3

#Extract
response = requests.get('https://jsonplaceholder.typicode.com/todos/')
data = pd.DataFrame(response.json())

#Transform
data = data[data['completed']==False]

#Load
conn = sqlite3.connect('sample_database.db')
data.to_sql('todo_table', conn, if_exists='replace', index=False)
conn.close()

#Retrieve
conn = sqlite3.connect('sample_database.db')
query = 'SELECT * FROM todo_table'
retrieved_data = pd.read_sql_query(query, conn)
conn.close()

print(retrieved_data.head())