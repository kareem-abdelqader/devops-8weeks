-- Replication user on the Source (app-source)
-- Run as root: sudo mysql
-- Replace CHANGE_ME with a strong random password.
-- NEVER commit the real password.

CREATE USER 'repl'@'172.31.35.105' IDENTIFIED BY 'CHANGE_ME';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'172.31.35.105';
SHOW GRANTS FOR 'repl'@'172.31.35.105';