CREATE DATABASE IF NOT EXISTS helpdesk_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'helpdesk'@'localhost'
    IDENTIFIED BY 'Helpdesk123!';

GRANT SELECT, INSERT, UPDATE ON helpdesk_db.* TO 'helpdesk'@'localhost';
FLUSH PRIVILEGES;

USE helpdesk_db;

CREATE TABLE IF NOT EXISTS tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    category VARCHAR(80) NOT NULL,
    description TEXT NOT NULL,
    priority ENUM('Lav', 'Middels', 'Høy') NOT NULL DEFAULT 'Middels',
    status ENUM('Ny', 'Under arbeid', 'Ferdig') NOT NULL DEFAULT 'Ny',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
