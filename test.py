import time
from simulation.building import grid, start, goal
from algorithm.astar import astar
from simulation.simulator import simulate
from algorithm.sensor_fusion import hazard_score

print("=== Step 9: Test It ===")
path = astar(grid, start, goal)
print("Initial safe path:")
print(path)

print("\n=== Step 10: Dynamic Fire Update ===")
# Simulate fire blocking a node on the path
grid[0][2] = 1
path = astar(grid, start, goal)
print("Path after fire breaks out at (0,2):")
print(path)

print("\n=== Step 11: Live Simulation Loop ===")
# Reserving original state
grid[0][2] = 0

try:
    for i in range(5): # Limit loop so it terminates nicely in terminal
        print(f"\n--- Iteration {i+1} ---")
        sensor_data = simulate()
        
        score = hazard_score(
            sensor_data["temperature"],
            sensor_data["smoke"],
            sensor_data["flame"]
        )
        
        print(f"Hazard Score: {score:.1f}")
        
        if score > 60:
            print("WARNING: Dangerous hazard detected! Updating map.")
            grid[2][3] = 1 # Mark as fire
        
        path = astar(grid, start, goal)
        print("Current Route:", path)
        
        time.sleep(1)
except KeyboardInterrupt:
    print("\nSimulation stopped.")
