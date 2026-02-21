import pandas as pd
from sqlalchemy import create_engine

user='postgres'
password='123'
host='localhost'
port='5432'
database='postgres'

engine= create_engine(
    f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
)

sql= 'select * from familia'
familia=pd.read_sql(sql, engine)

sql= 'select * from categoria'
categoria=pd.read_sql(sql, engine)

sql= 'select * from producto'
producto=pd.read_sql(sql, engine)

reporte_pivot=pd.merge(categoria, producto, how='outer', on='idcategoria')
reporte_pivot=reporte_pivot.rename(columns={'nombre_x':'categoria', 'nombre_y':'producto'})
reporte_pivot=reporte_pivot.fillna(0)
#reporte_pivot=reporte_pivot.pivot_table(index='producto', columns='categoria', aggfunc='size', fill_value=0)
print(reporte_pivot)


reportepivot=reporte_pivot.pivot_table(index='producto', columns='categoria', aggfunc='size', fill_value=0)
print(reportepivot)