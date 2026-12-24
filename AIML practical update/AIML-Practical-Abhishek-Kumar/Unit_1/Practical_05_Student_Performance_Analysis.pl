% Practical 5
% Title / Sub Topic: Classify students as topper, average, and fail using rule-based reasoning
% Description (from supplied PDF): Create a Prolog program for Student Performance Analysis that identifies toppers, average performers, and failed students using rules.

marks(abhishek, 88).
marks(riya, 72).
marks(aman, 35).
marks(neha, 91).

performance(Student, topper) :-
    marks(Student, Marks),
    Marks >= 85.
performance(Student, average) :-
    marks(Student, Marks),
    Marks >= 40,
    Marks < 85.
performance(Student, fail) :-
    marks(Student, Marks),
    Marks < 40.

% Example query: ?- performance(Student, Category).
% Sample Output:
% ?- performance(Student, Category).
% Student = abhishek, Category = topper ;
% Student = riya, Category = average ;
% Student = aman, Category = fail ;
% Student = neha, Category = topper.
