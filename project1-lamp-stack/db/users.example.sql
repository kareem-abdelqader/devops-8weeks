-- Run as MySQL root: sudo mysql < users.example.sql
-- Replace CHANGE_ME with a strong password first.
CREATE DATABASE IF NOT EXISTS app_db;
CREATE USER 'kemo'@'localhost' IDENTIFIED BY 'CHANGE_ME';
GRANT SELECT, INSERT, UPDATE, DELETE ON app_db.* TO 'kemo'@'localhost';
