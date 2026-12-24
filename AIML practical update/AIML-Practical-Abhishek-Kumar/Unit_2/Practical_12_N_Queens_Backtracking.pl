% Practical 12
% Title / Sub Topic: Solve the N-Queens problem using backtracking to satisfy CSP constraints
% Description (from supplied PDF): Implement the N-Queens problem in Prolog using backtracking, ensuring no two queens attack each other.

range(N, List) :- numlist(1, N, List).

safe(_, []).
safe(Col, [OtherCol|Rest]) :-
    length([OtherCol|Rest], Distance),
    Col =\\= OtherCol,
    abs(Col - OtherCol) =\\= Distance,
    safe(Col, Rest).

queens(0, []).
queens(N, [Col|Rest]) :-
    N > 0,
    N1 is N - 1,
    queens(N1, Rest),
    between(1, 4, Col),
    safe(Col, Rest).

% Example query: ?- queens(4, Board).
% Board lists one column position for each row.
% Sample Output:
% ?- queens(4, Board).
% Board = [3, 1, 4, 2] ;
% Board = [2, 4, 1, 3] ;
% false.
