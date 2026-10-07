#! /usr/bin/env python3
"""
BFS vacuum agent.

The agent uses breadth-first search over the grid to find the NEAREST dirt
(fewest moves) and walks the shortest path to it. When it is standing on
dirt it sucks. When no reachable dirt is left, it stops (alive = False).

Grid conventions (same as NewVacuumEnvironment.execute_action):
    Right -> (x+1, y)    Left -> (x-1, y)
    Up    -> (x, y-1)    Down -> (x, y+1)
"""
from collections import deque

from hw1 import NewVacuumEnvironment, TraceAgent
from agents4ev2 import Agent, Dirt, Wall

# action name -> (dx, dy). Order only matters for tie-breaking between
# equally short paths.
MOVES = {
    'Right': (1, 0),
    'Left': (-1, 0),
    'Up': (0, -1),
    'Down': (0, 1),
}


def bfs_path_to_nearest_dirt(env, start):
    """Breadth-first search from `start` to the closest cell containing Dirt.

    Returns a list of actions (e.g. ['Right', 'Right', 'Down']) that leads to
    that cell, [] if `start` itself has dirt, or None if no dirt is reachable.

    Example (3x3 interior, dirt only at (3, 1), agent at (1, 1)):
        bfs_path_to_nearest_dirt(env, (1, 1)) -> ['Right', 'Right']
    """
    if env.some_things_at(start, Dirt):
        return []

    frontier = deque([start])
    # came_from[cell] = (previous cell, action taken to reach cell)
    came_from = {start: None}

    while frontier:
        x, y = frontier.popleft()
        for action, (dx, dy) in MOVES.items():
            nxt = (x + dx, y + dy)
            if nxt in came_from:
                continue                      # already visited
            if not (0 <= nxt[0] < env.width and 0 <= nxt[1] < env.height):
                continue                      # off the grid
            if env.some_things_at(nxt, Wall):
                continue                      # blocked by a wall
            came_from[nxt] = ((x, y), action)
            if env.some_things_at(nxt, Dirt):
                return _rebuild_path(came_from, nxt)   # goal found
            frontier.append(nxt)

    return None   # no reachable dirt


def _rebuild_path(came_from, goal):
    """Walk came_from backwards from goal to start; return actions in order."""
    actions = []
    cell = goal
    while came_from[cell] is not None:
        cell, action = came_from[cell][0], came_from[cell][1]
        actions.append(action)
    actions.reverse()
    return actions


def BFSVacuumAgent(env):
    """Vacuum agent that heads for the nearest dirt using BFS.

    The percept from VacuumEnvironment only says 'Dirty'/'Clean' (no map), so
    the agent is given the environment and queries it for walls and dirt.
    """
    agent = Agent(lambda percept: 'NoOp')     # placeholder, replaced below

    def program(percept):
        if 'Dirty' in percept:
            return 'Suck'
        path = bfs_path_to_nearest_dirt(env, agent.location)
        if not path:                          # None: nothing left to clean
            agent.alive = False               # lets env.run() stop early
            return 'NoOp'
        return path[0]                        # replan every step (stays correct)

    agent.program = program
    return agent
