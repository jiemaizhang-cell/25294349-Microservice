-- *******************************************************************
-- ***** Assignment 2: INFS605 Microservices Programming Project *****
-- *******************************************************************
-- * Purpose: Create the PostgreSQL tables and insert sample data
-- * Author: Stephen Thorpe (9301663)
-- * Version: 1.8 (20 Oct 2025)
-- *******************************************************************

-- Create the students table
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    programme VARCHAR(100) DEFAULT 'Undeclared',
    attendance JSONB DEFAULT '[]',
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Insert sample data
INSERT INTO students (name, email, programme, attendance) VALUES
('Aroha Ngata', 'aroha.ngata@example.com', 'Computer Science', '[]'),
('Tane Mahuta', 'tane.mahuta@example.com', 'Information Systems', '[]'),
('Moana Rangi', 'moana.rangi@example.com', 'Business Analytics', '[]'),
('Wiremu Pita', 'wiremu.pita@example.com', 'Cyber Security', '[]'),
('Lani Tui', 'lani.tui@example.com', 'Software Engineering', '[]'),
('Malia Fetu', 'malia.fetu@example.com', 'Information Systems', '[]'),
('Sione Vaka', 'sione.vaka@example.com', 'Computer Science', '[]'),
('Tavita Fale', 'tavita.fale@example.com', 'Software Engineering', '[]'),
('Priya Sharma', 'priya.sharma@example.com', 'Data Science', '[]'),
('Ravi Patel', 'ravi.patel@example.com', 'Information Systems', '[]'),
('Anjali Mehta', 'anjali.mehta@example.com', 'Software Engineering', '[]'),
('Arjun Singh', 'arjun.singh@example.com', 'Computer Science', '[]'),
('Li Wei', 'li.wei@example.com', 'Software Engineering', '[]'),
('Zhang Mei', 'zhang.mei@example.com', 'Data Science', '[]'),
('Chen Yong', 'chen.yong@example.com', 'Information Systems', '[]'),
('Wang Xiu', 'wang.xiu@example.com', 'Cyber Security', '[]'),
('Kim Ji-hoon', 'kim.jihoon@example.com', 'Software Engineering', '[]'),
('Park Soo-jin', 'park.soojin@example.com', 'Information Systems', '[]'),
('Maria Santos', 'maria.santos@example.com', 'Business Analytics', '[]'),
('Juan Dela Cruz', 'juan.delacruz@example.com', 'Data Science', '[]'),
('Ahmad Rahman', 'ahmad.rahman@example.com', 'Information Systems', '[]'),
('Nur Aisyah', 'nur.aisyah@example.com', 'Computer Science', '[]'),
('Alice Smith', 'alice.smith@example.com', 'Software Engineering', '[]'),
('Bob Johnson', 'bob.johnson@example.com', 'Information Systems', '[]'),
('Charlie Brown', 'charlie.brown@example.com', 'Cyber Security', '[]'),
('Diana Prince', 'diana.prince@example.com', 'Software Engineering', '[]'),
('Ethan Hunt', 'ethan.hunt@example.com', 'Data Science', '[]'),
('Hannah Lee', 'hannah.lee@example.com', 'Information Systems', '[]'),
('Michael Scott', 'michael.scott@example.com', 'Business Analytics', '[]'),
('Rachel Green', 'rachel.green@example.com', 'Information Systems', '[]'),
('Stephen Thorpe', 'stephen.thorpe@example.com', 'Software Engineering', '[]');