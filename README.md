# BFS vacuum agent

Files
- bfs_vacuum.py  : bfs_path_to_nearest_dirt(env, start) and BFSVacuumAgent(env)
- demo_bfs.py    : trace on a small world + comparison with the random reflex agent
- hw1.py         : NewVacuumEnvironment, TraceAgent, BetterReflexVacuumAgent (bugs fixed)
- agents4ev2.py, utils4e.py : course framework files

Run:  python3 demo_bfs.py
Needs: pip install ipythonblocks numpy ipython

Usage in your own code:
    from bfs_vacuum import BFSVacuumAgent
    env = NewVacuumEnvironment(10, 10, bias=0.3)
    agent = BFSVacuumAgent(env)      # the agent needs the env to see walls/dirt
    env.add_thing(agent)
    env.run(200)

If your homework file is named main.py instead of hw1.py, change
`from hw1 import ...` in bfs_vacuum.py and demo_bfs.py to `from main import ...`.
