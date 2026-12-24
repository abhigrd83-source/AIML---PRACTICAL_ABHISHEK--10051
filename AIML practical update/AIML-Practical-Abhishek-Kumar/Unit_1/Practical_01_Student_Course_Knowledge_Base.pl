% Practical 1
% Title / Sub Topic: Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database)
% Description (from supplied PDF): Write a basic Visual Prolog program to define a simple Knowledge Base of facts (e.g., student-course enrollment or a "likes" relationship database) to understand the core structure of Domains, Predicates, Clauses, and Goals.

student(abhishek).
student(riya).
course(ai).
course(java).
enrolled(abhishek, ai).
enrolled(abhishek, java).
enrolled(riya, ai).

% Example queries:
% ?- enrolled(abhishek, Course).
% ?- student(riya).
% Sample Output:
% ?- enrolled(abhishek, Course).
% Course = ai ;
% Course = java.
%
% ?- student(riya).
% true.
