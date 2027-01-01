A rover must carry a book from the front of a classroom to the back door. One route is short with three tight bends. A longer route goes straight along an aisle. Sketch the sizes of the desks and rover before choosing.

## I1　Give a thin line room for a body { #I1 }

Draw the floor as little squares. Colour cells containing table legs black, leave confirmed free space white and use question marks for unseen areas. This is a [[grid|grid map]]. A question mark means unknown. Treating it as empty could be risky.

Suppose the rover is a circle 40 cm across. To plan for its centre alone, extend obstacles outwards by the 20 cm radius. Add some margin for measurement error. The enlarged region is **where the centre must stay out**. For a rectangle also check where the corners sweep during turns.

{{diagram:route}}

## I2　What if we have no map? { #I2 }

Call the starting point the origin and record nearby walls and doors. A wheel reading suggests how far the rover moved. The next observation gives a new position of the door relative to the rover. Combine these clues to update both the rover position and the map. This is [[slam|simultaneous localization and mapping]], or SLAM.

On returning to the first door, the rover recognises somewhere it has already been. This is a **loop closure**. If the estimated route didn’t quite close, use the reunion to review errors along the way. Similar doors can fool the system. Matching colour alone is weak evidence.

## I3　How do we choose a route? { #I3 }

Allow moves only up, down, left or right. Label the start 0 and reachable neighbours 1. Label their unvisited neighbours 2. Spread out layer by layer. With equal costs per move, this **breadth-first search**, or BFS, gives the fewest steps when it reaches the goal.

Now imagine carpet costs three seconds per cell and tiles cost one. Fewer steps may take longer. Processing the cell with the least total time so far gives a method for nonnegative costs called Dijkstra’s search.

Add an optimistic estimate of the time left to focus the search towards the goal. That gives [[astar|A* search]]. In this four-way grid, the remaining row and column distances added together and multiplied by the quickest cell time give an estimate that cannot be too high.

<details class="extra" id="further" markdown="1">
<summary>Go further · Different constraints suggest different searches</summary>

| Constraint | Approach |
| --- | --- |
| A small part of the map keeps changing | D* Lite reuses previous search work and updates affected parts. |
| A car cannot turn on the spot | Hybrid A* also considers headings and feasible turning arcs when extending a route. |
| An arm has too many joints to search a fine grid | A probabilistic roadmap (PRM) samples feasible poses and connects them. A rapidly exploring random tree (RRT) grows towards sampled poses from the start. |
| A feasible route could be improved | RRT* reconnects nearby points. Under suitable assumptions its cost can approach the optimum as samples accumulate. |
| Motion should be smoother | Trajectory optimisation expresses time, smoothness and feasibility as costs and constraints to find better motion. |

</details>

## I4　Put the route on a clock { #I4 }

A [[path|path]] says where to go. A [[trajectory|trajectory]] adds positions and speeds over time. Suppose the 1 m route averages 0.25 m/s through the bends. It takes 4 seconds. A 1.2 m route at an average of 0.4 m/s takes only 3 seconds.

A real rover needs time to speed up and to slow before a bend. Measuring position and correcting departures along the way is tracking. If a chair moves into the route, reconsider whether the rover can stop or take another path.

## I5　When should the rover wait or try again? { #I5 }

Use four modes for a trip. Wait, drive, hand over the book and return. Define every transition. For example, only enter handover after the nose reaches the line and motion has stopped. These finite modes and switching rules form a [[fsm|finite state machine]].

If two vehicles need the same narrow aisle, agree on priority, who waits and how to return to waiting when a reply is overdue. Choosing the task and planning its route are two different decisions.

## I6　When is learning from examples useful? { #I6 }

A person demonstrates steering around a chair. A program learns from paired images and actions. That is [[imitation|imitation learning]]. It may never have seen views from a mistake, so include demonstrations of recovery.

In a computer simulation the rover can try actions, earn points for stopping and lose points for collisions. Learning to increase the long-term score is [[rl|reinforcement learning]]. Reward speed alone and it may cut corners while dropping books. Test the scoring rule too.

## I7　Commands, a body and a room { #I7 }

“Take the blue book to the door” involves language, pictures, body dimensions, available actions and observing their consequences. This interaction through a body is part of [[embodied|embodied intelligence]].

A program that recognises a blue book may still miss low obstacles. Compare the old rules and the learned approach in the same new rooms. Record success rates, computation delays and kinds of failure to see which problem was solved.

---
Why can a centre line that avoids every table leg still lead to a collision?
The rover has width. Allow for the body around each obstacle and for the sweep of corners during turns. A single point cannot represent all of that.
Draw a five-by-five text grid with a start, a goal and a chair. Let me number it in layers to find the fewest steps. Change two cells into slow carpet and ask whether the quickest route changes.
