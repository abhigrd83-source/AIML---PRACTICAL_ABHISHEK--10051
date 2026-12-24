% Practical 6
% Title / Sub Topic: Implement Breadth-First Search (BFS) to find the shortest path in a graph
% Description (from supplied PDF): Implement a graph traversal algorithm using Breadth-First Search (BFS) in Prolog to find the shortest path between two nodes.

connected(a, b). connected(b, a).
connected(a, c). connected(c, a).
connected(b, d). connected(d, b).
connected(c, e). connected(e, c).
connected(d, f). connected(f, d).
connected(e, f). connected(f, e).

bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([Path|Queue], Goal, Result) :-
    Path = [Current|_],
    findall([Next|Path],
        (connected(Current, Next), \\+ member(Next, Path)),
        NewPaths),
    append(Queue, NewPaths, NewQueue),
    bfs_queue(NewQueue, Goal, Result).

% Example query: ?- bfs(a, f, Path).
% Sample Output:
% ?- bfs(a, f, Path).
% Path = [a, b, d, f].
