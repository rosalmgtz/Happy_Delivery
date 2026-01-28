
DROP TABLE IF EXISTS usuarios;

CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    rol TEXT CHECK(rol IN ('Admin', 'Repartidor', 'Cliente')),
    ambiente TEXT CHECK(ambiente IN ('DEV', 'QA', 'PROD')),
    detalles_extra TEXT
);

INSERT INTO usuarios (nombre, email, password, rol, ambiente, detalles_extra) VALUES 
('Admin_Local', 'admin.qa@happy.com', '1j.m46j7EfJG-Xq4', 'Admin', 'QA', 'Permisos: all'),
('Pedro_Repartidor', 'pedro.moto@happy.com', 'zKeFoYHA5L8Sm81-', 'Repartidor', 'QA', 'Vehiculo: Moto Honda'),
('Rosalba_Gutierrez', 'rosalba.gutierrez@happy.com', 'rqzt3dY4kBlMX8Lc', 'Cliente', 'QA', 'Preferencias: Notificaciones ON'),
('Dev_Tester', 'dev@happy.com', 'APG1nJ6Fdtvb_qCZ', 'Admin', 'DEV', 'Usuario de desarrollo'),
('Prod_Viewer', 'prod.read@happy.com', 'PetW8EMXUnyyjhDt', 'Cliente', 'PROD', 'Lectura solamente');