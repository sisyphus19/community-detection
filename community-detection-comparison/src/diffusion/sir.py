import random
from collections import defaultdict
from src.config import RANDOM_SEED

def simulate_sir(G, communities, beta=0.1, gamma=0.05, max_steps=50, initial_infected=1):
    random.seed(RANDOM_SEED)
    nodes = list(G.nodes())
    
    # Map node to community ID for tracking intra vs inter spread
    node_to_comm = {}
    for cid, comm in enumerate(communities):
        for node in comm:
            node_to_comm[node] = cid
            
    # Initialize States
    # 0 = Susceptible, 1 = Infected, 2 = Recovered
    state = {node: 0 for node in nodes}
    
    # Randomly infect initial nodes
    seeds = random.sample(nodes, initial_infected)
    for s in seeds:
        state[s] = 1
        
    history = []
    
    for step in range(max_steps):
        new_state = state.copy()
        
        current_infected = [n for n, s in state.items() if s == 1]
        
        if not current_infected:
            break # Epidemic ended
            
        intra_spreads = 0
        inter_spreads = 0
        
        # Spread phase
        for inf_node in current_infected:
            for neighbor in G.neighbors(inf_node):
                if state[neighbor] == 0: # Susceptible
                    if random.random() < beta:
                        new_state[neighbor] = 1 # Becomes infected
                        
                        # Track if spread is within or across communities
                        if node_to_comm.get(inf_node, -1) == node_to_comm.get(neighbor, -1):
                            intra_spreads += 1
                        else:
                            inter_spreads += 1
                            
        # Recovery phase
        for inf_node in current_infected:
            if random.random() < gamma:
                new_state[inf_node] = 2 # Recovers
                
        state = new_state
        
        S_count = list(state.values()).count(0)
        I_count = list(state.values()).count(1)
        R_count = list(state.values()).count(2)
        
        history.append({
            'step': step,
            'S': S_count,
            'I': I_count,
            'R': R_count,
            'intra_spreads': intra_spreads,
            'inter_spreads': inter_spreads
        })
        
    return history

def sir_simulation(G, start_node, beta=0.3, gamma=0.1, steps=20):
    state = {n: "S" for n in G.nodes()}
    state[start_node] = "I"

    infected_nodes = set([start_node])

    for _ in range(steps):
        new_state = state.copy()

        for node in G.nodes():
            if state[node] == "I":
                for nei in G.neighbors(node):
                    if state[nei] == "S" and random.random() < beta:
                        new_state[nei] = "I"
                        infected_nodes.add(nei)

                if random.random() < gamma:
                    new_state[node] = "R"

        state = new_state

    return infected_nodes
