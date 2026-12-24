% Practical 7
% Title / Sub Topic: Implement Greedy Best-First Search using a heuristic function to find a path in a graph
% Description (from supplied PDF): Implement Greedy Best-First Search in Prolog, using a heuristic function to guide node expansion toward the goal.

edge(a, b). edge(a, c).
edge(b, d). edge(b, e).
edge(c, f). edge(e, g). edge(f, g).

heuristic(a, 7). heuristic(b, 5). heuristic(c, 4).
heuristic(d, 6). heuristic(e, 2). heuristic(f, 1).
heuristic(g, 0).

greedy(Start, Goal, Path) :-
    greedy_visit(Start, Goal, [Start], Rev),
    reverse(Rev, Path).

greedy_visit(Goal, Goal, Path, Path).
greedy_visit(Current, Goal, Visited, Path) :-
    findall(H-Next,
        (edge(Current, Next), \\+ member(Next, Visited),
         heuristic(Next, H)),
        Choices),
    keysort(Choices, [_-Best|_]),
    greedy_visit(Best, Goal, [Best|Visited], Path).

% Example query: ?- greedy(a, g, Path).
% Sample Output:
% ?- greedy(a, g, Path).
% Path = [a, c, f, g].
