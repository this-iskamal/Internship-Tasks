-- Cretae Database audit_demo
CREATE DATABASE IF NOT EXISTS audit_demo;
USE audit_demo;


-- Create audit_logs table
CREATE TABLE IF NOT EXISTS audit_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    action VARCHAR(100),
    resource VARCHAR(100),
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45),
    status VARCHAR(20),
    details TEXT
);



-- Create read-only user (access control) for audit_logs table as audit log are immutable
CREATE USER IF NOT EXISTS 'audit_viewer'@'localhost' IDENTIFIED BY '1111';
GRANT SELECT ON audit_demo.audit_logs TO 'audit_viewer'@'localhost';
FLUSH PRIVILEGES;