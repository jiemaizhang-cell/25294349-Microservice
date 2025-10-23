CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT
);


INSERT INTO courses (name, description) VALUES
('INFS605 Microservices', 'Core concepts, design principles, and practical application of microservices architecture.'),
('COMP701 Advanced Programming', 'In-depth exploration of advanced programming techniques, design patterns, and performance tuning.'),
('DATA600 Data Science Fundamentals', 'Fundamentals of data science, including cleaning, exploratory analysis, and visualization.'),
('CYBER801 Network Security', 'Principles of network security, cryptographic techniques, and secure protocols.'),
('MGMT502 Project Management', 'Skills in project planning, execution, monitoring, and team leadership.'),
('INFS606 Cloud Computing', 'Application of cloud platforms (AWS/Azure/GCP) and infrastructure management.'),
('COMP702 AI and Machine Learning', 'Algorithms in Artificial Intelligence and Machine Learning, such as deep learning and NLP.'),
('FINA501 Financial Accounting', 'Basic financial reporting, accounting principles, and corporate valuation.'),
('DESI400 Design Thinking', 'Human-centered design thinking methodologies and innovation practices.'),
('SOCI301 Global Sociology', 'Social change, cultural conflict, and social structures in a globalized context.'),
('INFS607 Database Systems', 'Advanced management and optimization of relational and NoSQL database systems.'),
('LANG201 Professional Writing', 'Professional writing and communication skills for business and technical contexts.');