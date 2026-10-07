#! /usr/bin/env python3
"""Compare the random reflex agent with the BFS agent on identical worlds."""
import copy
import random

from hw1 import NewVacuumEnvironment, TraceAgent, BetterReflexVacuumAgent
from agents4ev2 import Dirt
from bfs_vacuum import BFSVacuumAgent, bfs_path_to_nearest_dirt


def count_dirt(env):
    return len([t for t in env.things if isinstance(t, Dirt)])


def run_trial(agent_kind, seed, size=10, bias=0.3, max_steps=2000):
    random.seed(seed)
    env = NewVacuumEnvironment(size, size, bias=bias)
    agent = BFSVacuumAgent(env) if agent_kind == 'bfs' else BetterReflexVacuumAgent()
    env.add_thing(agent, (1, 1))
    steps = 0
    while steps < max_steps and count_dirt(env) > 0 and agent.alive:
        env.step()
        steps += 1
    return steps, agent.performance, count_dirt(env)


def small_trace():
    """Tiny world with a step-by-step trace of the BFS agent."""
    random.seed(1)
    env = NewVacuumEnvironment(6, 6, bias=0.25)
    agent = TraceAgent(BFSVacuumAgent(env))
    env.add_thing(agent, (1, 1))
    print("Dirt at:", sorted(t.location for t in env.things if isinstance(t, Dirt)))
    print("BFS path from (1, 1):", bfs_path_to_nearest_dirt(env, (1, 1)))
    env.run(60)
    print("Dirt left:", count_dirt(env), " performance:", agent.performance)


if __name__ == '__main__':
    print("=== Trace on a 6x6 world ===")
    small_trace()

    print("\n=== 10x10 worlds, bias 0.3, 5 seeds (steps used / performance / dirt left) ===")
    print("%-6s %-22s %-22s" % ("seed", "random reflex", "BFS"))
    for seed in range(5):
        r = run_trial('random', seed)
        b = run_trial('bfs', seed)
        print("%-6d %-22s %-22s" % (seed, "%d / %d / %d" % r, "%d / %d / %d" % b))
