SELECT courses.title,
       COUNT(enrollments.student_id) AS total
FROM courses
JOIN enrollments
ON courses.course_id = enrollments.course_id
GROUP BY courses.title
HAVING COUNT(enrollments.student_id) >= 2;