% Practical 3
% Title / Sub Topic: Perform append, reverse, member search, and list length operations
% Description (from supplied PDF): Write a Prolog program to perform list manipulation operations (appending two lists, reversing a list, and searching for an element).

append_lists([], L, L).
append_lists([H|T], L, [H|R]) :-
    append_lists(T, L, R).

reverse_list([], []).
reverse_list([H|T], R) :-
    reverse_list(T, RT),
    append_lists(RT, [H], R).

member_search(X, [X|_]).
member_search(X, [_|T]) :-
    member_search(X, T).

list_length([], 0).
list_length([_|T], N) :-
    list_length(T, N1),
    N is N1 + 1.

% Example queries:
% ?- append_lists([1,2], [3,4], R).
% ?- reverse_list([a,b,c], R).
% ?- member_search(b, [a,b,c]).
% ?- list_length([a,b,c,d], N).
% Sample Output:
% ?- append_lists([1,2], [3,4], R).
% R = [1, 2, 3, 4].
%
% ?- reverse_list([a,b,c], R).
% R = [c, b, a].
%
% ?- member_search(b, [a,b,c]).
% true.
%
% ?- list_length([a,b,c,d], N).
% N = 4.
