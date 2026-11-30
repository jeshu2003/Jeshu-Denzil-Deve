create database mock_test;
use mock_test;

create table Students(
	student_id int,
    student_name varchar(35),
    department varchar(30),
    marks int
);
insert into Students values
(101,'Arun','CSE',85),
(102,'Priya','IT',92),
(103,'Kavin','ECE',78),
(104,'Divya','CSE',88),
(105,'Rahul','IT',67),
(106,'Meena','CSE',95);
select * from Students;

create table Employees(
	emp_id int,
    emp_name varchar(35),
    department varchar(35),
    salary int
);
insert into Employees values
(1,'Arun','IT',30000),
(2,'Priya','HR',40000),
(3,'Kavin','IT',50000),
(4,'Divya','HR',35000),
(5,'Ravi','Finance',60000);
select * from employees;

select student_name,marks from students;

select * from students
where marks > 80;

select * from students
where department = "CSE";

select * from students
where marks between 70 and 90;

select * from students
where student_name like "A%";

select count(*) as Total_Students
from students;

select max(marks) as Highest_marks
from students;

select avg(marks) as Average_Marks
from students;

select distinct department from students;

select department,count(*) as No_Of_Students
from students
group by department;

select department,avg(marks) as Average_Marks
from students
group by department;

select department,count(*) as No_of_students
from students
group by department
having count(*) > 1;

select emp_name,salary
from employees
order by salary desc
limit 1 offset 1;

select student_name,marks
from students
order by marks desc
limit 1 offset 2;

select * from employees
where salary > 40000;

 select * from employees
 where salary > (select avg(salary) from employees);
 
 select *,
 case
	when marks > 90 then 'A'
	when marks > 80 then 'B' 
	when marks > 70 then 'C' 
	when marks > 60 then 'D'
	else 'F' end as Grade
 from students;
 
 select * from employees
 where (department,salary) in (select department,max(salary) from employees
 group by department);
 
 select * from students s1
 where marks > (select avg(marks) from students s2
 where s1.department = s2.department);
 
 select * from (
 select *,dense_rank() over(partition by department order by salary desc) as Rank_No
 from employees
 )as Top_Two where Rank_No <= 2;
 
 select * from(
 select *,dense_rank() over(partition by department order by salary desc) as Rank_No
 from employees
 )as Second_Highest where Rank_No = 2;
 
 select * from(
	select *,dense_rank() over(order by marks desc) as Rank_No
    from students
)as Rank_Student;

with Duplicate_Rec as(
select *,row_number() over(
	partition by emp_id,emp_name,department,
    salary order by emp_id) as Row_No
from employees)select * from Duplicate_Rec
where Row_No > 1;

with Running_Total as(
select *,sum(salary) over(order by emp_id) as Running_Total
from employees
)select * from Running_Total;

with Dept_Emp_Salary as(
	select *,avg(salary) over(partition by department) as Department_Avg
    from employees
)select * from Dept_Emp_Salary;

with Dept_Emp_Salary_Stats as(
	select *,avg(salary) over(partition by department) as Department_Avg
    from employees
)select * from Dept_Emp_Salary_Stats
where salary > Department_Avg;

with Highest_Scorer as(
	select *,dense_rank() over(
		partition by department 
        order by marks desc) as Rank_No
from students)select * from Highest_Scorer
where Rank_No = 1;

with Avg_Stats as(
	select department,
    avg(salary) over(
    partition by department) as Avg_Dept_Salary
from employees)select * from Avg_Stats
where Avg_Dept_Salary > 40000;

