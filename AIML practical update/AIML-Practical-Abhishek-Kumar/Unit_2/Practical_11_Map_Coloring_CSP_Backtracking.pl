% Practical 11
% Title / Sub Topic: Represent a Map-Coloring problem as a CSP and solve it using backtracking search
% Description (from supplied PDF): Represent the Map-Coloring problem in Prolog as a CSP and solve it using backtracking search.

color(red). color(green). color(blue).
adjacent(a, b). adjacent(b, c). adjacent(c, a).
adjacent(b, d). adjacent(c, d).

different(A, B) :- adjacent(A, B); adjacent(B, A).

valid([], _).
valid([Region-Color|Rest], Assigned) :-
    \\+ (member(Other-OtherColor, Assigned),
        different(Region, Other),
        Color = OtherColor),
    valid(Rest, [Region-Color|Assigned]).

map_coloring(Assignment) :-
    Assignment = [a-CA, b-CB, c-CC, d-CD],
    color(CA), color(CB), color(CC), color(CD),
    valid(Assignment, []).

% Example query: ?- map_coloring(A).
% Sample Output:
% ?- map_coloring(A).
% A = [a-red, b-green, c-blue, d-red] ;
% ... (other valid assignments may also be returned)
