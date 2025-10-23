CREATE TABLE IF NOT EXISTS enrollments (
    id SERIAL PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrolled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(student_id, course_id)
);


INSERT INTO enrollments (student_id, course_id)
SELECT 1, 1
WHERE NOT EXISTS (SELECT 1 FROM enrollments WHERE student_id=1 AND course_id=1);

INSERT INTO enrollments (student_id, course_id)
SELECT 2, 3
WHERE NOT EXISTS (SELECT 1 FROM enrollments WHERE student_id=2 AND course_id=3);
