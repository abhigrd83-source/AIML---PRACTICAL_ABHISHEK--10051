% Practical 9
% Title / Sub Topic: Implement Hill Climbing for optimization problems
% Description (from supplied PDF): Implement the Hill Climbing Algorithm to find the optimum solution for a numerical optimization problem.

value(X, V) :-
    V is -((X - 3) * (X - 3)) + 9.

best_neighbor(X, Best) :-
    L is max(0, X - 1),
    R is min(6, X + 1),
    value(X, VX), value(L, VL), value(R, VR),
    (VL > VX -> Best = L
    ; VR > VX -> Best = R
    ; Best = X).

hill_climb(X, X) :-
    best_neighbor(X, X), !.
hill_climb(X, Best) :-
    best_neighbor(X, Next),
    hill_climb(Next, Best).

% Example query: ?- hill_climb(0, Best), value(Best, Score).
% Sample Output:
% ?- hill_climb(0, Best), value(Best, Score).
% Best = 3,
% Score = 9.
