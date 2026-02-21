create table familia

(

idfamilia serial primary key,

  nombre varchar(30),

  descripcion varchar(50)

);

create table categoria

(

idcategoria serial primary key ,

  nombre varchar(30),

  idfamilia int

);

create table producto

(

idproducto serial primary key ,

nombre varchar(30),

stock int,

monto double PRECISION,

idcategoria int

);







insert into familia (nombre, descripcion) values ('Bebidas','Todo sobre bebidas');

insert into familia (nombre, descripcion) values ('Lácteos','Todo sobre lácteos');

insert into familia (nombre, descripcion) values ('Escolar','Todo sobre escolar');



insert into categoria (nombre, idfamilia) values ('Gaseosa', 1);

insert into categoria (nombre, idfamilia) values ('Agua Mineral', 1);

insert into categoria (nombre, idfamilia) values ('Jugo', 1);

insert into categoria (nombre, idfamilia) values ('Queso', 2);

insert into categoria (nombre, idfamilia) values ('Leche', 2);



insert into producto (nombre, stock, monto, idcategoria) values ('KR 2L',100,5.5,1);

insert into producto (nombre, stock, monto, idcategoria) values ('BLACK 2L',50,6.5,1);

insert into producto (nombre, stock, monto, idcategoria) values ('SOCOSANI 150ML',80,1.5,2);





SELECT * FROM PRODUCTO;



