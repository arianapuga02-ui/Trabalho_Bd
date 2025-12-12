CREATE DATABASE protutoria;
USE protutoria;

CREATE TABLE professores (
    id INT PRIMARY KEY,
    matricula VARCHAR(20) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    disciplina VARCHAR(50) NOT NULL
);
