create database suporte_ti;
use suporte_ti;

create table tecnicos(
	id int auto_increment primary key,
    nome varchar(50) not null,
    nivel varchar(20) not null
);

create table chamado(
	id int auto_increment primary key,
    nome_fun varchar(50) not null,
    setor varchar(20) not null,
    descricao varchar(150) not null
);

 CREATE USER 'tecnico'@'localhost'
 IDENTIFIED BY 'Tec@2026';
 
 GRANT SELECT, UPDATE ON suporte_ti.chamado
 TO 'tecnico'@'localhost';
 
  CREATE USER 'funcionario'@'localhost'
 IDENTIFIED BY 'Fun@2026';
 
 GRANT SELECT, INSERT ON suporte_ti.chamado
 TO 'funcionario'@'localhost';
 
  SHOW GRANTS FOR 'tecnico'@'localhost';
  SHOW GRANTS FOR 'funcionario'@'localhost';
  
  SELECT * FROM chamado;
  SELECT * FROM tecnicos;
