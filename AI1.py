#Implement Breadh First Search for 8-Puzzle Problem
from collections import deque

start = (1, 2, 3,
                   4, 0, 6,
                   7, 5, 8)

goal = (1, 2, 3,
                4, 5, 6,
                7, 8, 0)

q = deque([(start, [ ])])
visited = set( )

while q:
    state, path = q.popleft( )

    if state == goal:
        print("Solution:", path + [state])
        break

    if state in visited:
        continue

    visited.add(state)
    pos = state.index(0)
    r, c = divmod(pos, 3)

    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_pos = nr * 3 + nc
            s = list(state)
            s[pos], s[new_pos] = s[new_pos], s[pos]
            q.append((tuple(s), path + [state]))

    
            
            

        
    
