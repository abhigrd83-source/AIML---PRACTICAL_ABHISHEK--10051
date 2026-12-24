% Practical 4
% Title / Sub Topic: Develop a timetable database and answer queries regarding faculty, subjects, and classrooms
% Description (from supplied PDF): Develop a Visual Prolog program to represent a College Timetable Knowledge Base and answer queries about faculty, subjects, and classrooms.

timetable(monday, '09:00', mathematics, 'Dr Sharma', C101).
timetable(monday, '10:00', artificial_intelligence, 'Prof Verma', C102).
timetable(tuesday, '09:00', python, 'Ms Singh', C103).
timetable(wednesday, '11:00', java, 'Mr Gupta', C101).
timetable(thursday, '10:00', database, 'Dr Rao', C104).

faculty_subject(Faculty, Subject) :-
    timetable(_, _, Subject, Faculty, _).

classroom_subject(Room, Subject) :-
    timetable(_, _, Subject, _, Room).

% Example queries:
% ?- timetable(monday, Time, Subject, Faculty, Room).
% ?- faculty_subject('Prof Verma', Subject).
% ?- classroom_subject(C101, Subject).
% Sample Output:
% ?- timetable(monday, Time, Subject, Faculty, Room).
% Time = '09:00', Subject = mathematics, Faculty = 'Dr Sharma', Room = C101 ;
% Time = '10:00', Subject = artificial_intelligence, Faculty = 'Prof Verma', Room = C102.
%
% ?- faculty_subject('Prof Verma', Subject).
% Subject = artificial_intelligence.
%
% ?- classroom_subject(C101, Subject).
% Subject = mathematics ;
% Subject = java.
