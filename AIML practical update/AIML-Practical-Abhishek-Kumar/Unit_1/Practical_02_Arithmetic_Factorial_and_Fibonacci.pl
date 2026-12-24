% Practical 2
% Title / Sub Topic: Implement arithmetic operations, Factorial, and Fibonacci Series using recursion
% Description (from supplied PDF): Implement a Prolog program to demonstrate basic arithmetic operations, finding the Factorial of a number, and generating the Fibonacci series.

sum(A, B, S) :- S is A + B.
product(A, B, P) :- P is A * B.

factorial(0, 1).
factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.

fibonacci(0, 0).
fibonacci(1, 1).
fibonacci(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, F1),
    fibonacci(N2, F2),
    F is F1 + F2.

% Example queries:
% ?- sum(5, 3, S).
% ?- factorial(5, F).
% ?- fibonacci(7, F).
% Sample Output:
% ?- sum(5, 3, S).
% S = 8.
%
% ?- factorial(5, F).
% F = 120.
%
% ?- fibonacci(7, F).
% F = 13.
