-- Please put your answer to Question 1 here!
SELECT department_id, AVG(salaries.amount) AS average_salary
FROM employees
JOIN salaries ON employees.emp_id = salaries.emp_id
GROUP BY employees.department_id;