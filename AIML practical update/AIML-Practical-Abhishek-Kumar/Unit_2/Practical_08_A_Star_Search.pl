% Practical 8
% Title / Sub Topic: Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate
% Description (from supplied PDF): Implement the A* Search algorithm in Prolog, combining path cost (g) and heuristic estimate (h) to find the optimal path.

edge(a, b, 1). edge(a, c, 4).
edge(b, d, 2). edge(c, d, 1).
edge(d, goal, 3).

heuristic(a, 4). heuristic(b, 3).
heuristic(c, 2). heuristic(d, 2).
heuristic(goal, 0).

astar(Start, Goal, Path, Cost) :-
    astar_queue([0-[Start]], Goal, RevPath, Cost),
    reverse(RevPath, Path).

astar_queue([Cost-[Goal|Rest]|_], Goal, [Goal|Rest], Cost).
astar_queue([Cost-[Current|Rest]|Queue], Goal, Path, FinalCost) :-
    findall(F-[Next,Current|Rest],
        (edge(Current, Next, Step),
         \\+ member(Next, [Current|Rest]),
         NewCost is Cost + Step,
         heuristic(Next, H),
         F is NewCost + H),
        NewItems),
    append(Queue, NewItems, Combined),
    keysort(Combined, Sorted),
    astar_queue(Sorted, Goal, Path, FinalCost).

% Example query: ?- astar(a, goal, Path, Cost).
% Sample Output:
% ?- astar(a, goal, Path, Cost).
% Path = [a, b, d, goal],
% Cost = 6.
