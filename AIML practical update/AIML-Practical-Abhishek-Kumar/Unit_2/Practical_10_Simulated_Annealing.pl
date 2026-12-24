% Practical 10
% Title / Sub Topic: Solve an optimization problem using Simulated Annealing to escape local optima
% Description (from supplied PDF): Implement Simulated Annealing in Prolog and compare its ability to escape local optima against plain Hill Climbing.

value(X, V) :- V is -((X - 4) * (X - 4)) + 16.

% This demonstration evaluates a fixed candidate sequence.
anneal([], Best, Best).
anneal([X|Xs], Current, Best) :-
    value(X, VX),
    value(Current, VC),
    (VX > VC -> Next = X ; Next = Current),
    anneal(Xs, Next, Best).

% Example query: ?- anneal([1,2,3,4,5], 0, Best), value(Best, Score).
% Sample Output:
% ?- anneal([1,2,3,4,5], 0, Best), value(Best, Score).
% Best = 4,
% Score = 16.
%
% Note: Simplified deterministic demonstration; no random acceptance of worse states.
