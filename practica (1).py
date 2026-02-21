import pandas as pd
from sqlalchemy import create_engine

user='postgres'
password='123'
host='10.0.222.3'
port='5432'
database='probando'

engine= create_engine(
    f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
)
sql='select * from familia'
familia= pd.read_sql(sql, engine)
print(familia)

sql= 'select * from categoria'
cateegoria= pd.read_sql(sql, engine)
print(cateegoria)

#CREAR LA VISTA

reporte_cat1= pd.merge(cateegoria,familia, how='outer', on='idfamilia')  

#CAMBIAR LOS NOMBRES DE COLUMNA

reporte_cat1= reporte_cat1.rename(columns={'nombre_x':'categoria','nombre_y':'familia'})
print(reporte_cat1)

#CONTEO DE CATEGORIAS POR FAMILIA

reporte_pivot=reporte_cat1.pivot_table(
    index='familia',
    columns='categoria',
    aggfunc= 'size',
    fill_value=0
)
print(reporte_pivot)