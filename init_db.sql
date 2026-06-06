CREATE TABLE IF NOT EXISTS admin_users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    status VARCHAR(50) NOT NULL
);

INSERT INTO admin_users (username, status) VALUES 
('Anin', 'Super Admin'),
('Drizzle_Member', 'Moderator');
