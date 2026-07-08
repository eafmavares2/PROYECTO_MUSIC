CREATE DATABASE musica;

CREATE TABLE artistas(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    pais VARCHAR(50)
);

CREATE TABLE canciones(
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    album VARCHAR(100),
    genero VARCHAR(50),
    artista_id INT NOT NULL,
    FOREIGN KEY (artista_id) REFERENCES artistas(id)
);

INSERT INTO artistas(nombre,pais)
VALUES
('Feid','Colombia'),
('Omar Courtz','Puerto Rico'),
('Daniel Caesar','Canadá');

INSERT INTO canciones(titulo,album,genero,artista_id)
VALUES
('Porfa','FERXXO','Reguetón',1),
('Si Estás Con Alguien','POR SI MAÑANA NO ESTOY','Reguetón',2),
('Best Part','Freudian','R&B',3);