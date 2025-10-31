"""
Food Delivery Dispatch System - Performance Simulation
Author: Sanuli Hansi
Date: October 2025
Deliverable 01 - Performance Modeling
"""

import simpy
import random
import pandas as pd
import statistics
import matplotlib.pyplot as plt

# PARAMETERS
NUM_RIDERS = 3               # Number of available delivery riders
SIM_TIME = 60                # Simulation time (minutes)
ORDER_INTERVAL = (2, 8)      # Time gap between new orders (minutes)
DELIVERY_TIME = (10, 25)     # Time taken per delivery (minutes)
DATASET_FILE = "food_delivery_dataset.csv"

# DATASET GENERATION
def generate_dataset():
    """Generate a dataset of 10 random food delivery orders and save to CSV."""
    data = []
    for i in range(1, 11):
        order_id = f"ORD{i:03d}"
        restaurant = random.choice(["KFC", "Pizza Hut", "Burger King", "Domino’s", "Subway"])
        customer = random.choice(["Colombo", "Galle", "Kandy", "Negombo", "Matara"])
        distance_km = round(random.uniform(1.0, 15.0), 2)
        prep_time = random.randint(5, 20)
        order_time = random.randint(0, 60)
        data.append([order_id, restaurant, customer, distance_km, prep_time, order_time])
    
    df = pd.DataFrame(data, columns=["Order ID", "Restaurant", "Customer Location",
                                     "Distance (km)", "Preparation Time (min)", "Order Time (min)"])
    df.to_csv(DATASET_FILE, index=False)
    print(f"Dataset generated successfully: {DATASET_FILE}")
    return df

# SIMULATION LOGIC
def customer(env, order_id, riders, results):
    """Simulate each food order."""
    arrival_time = env.now
    print(f"[{arrival_time:.2f}] Order {order_id} placed.")
    
    with riders.request() as request:
        yield request  # Wait for an available rider
        wait_time = env.now - arrival_time
        delivery_duration = random.uniform(*DELIVERY_TIME)
        yield env.timeout(delivery_duration)
        
        total_time = env.now - arrival_time
        print(f"[{env.now:.2f}] Order {order_id} delivered in {total_time:.2f} minutes.")
        
        results.append({
            "Order ID": order_id,
            "Wait Time (min)": round(wait_time, 2),
            "Delivery Time (min)": round(delivery_duration, 2),
            "Total Time (min)": round(total_time, 2)
        })

def order_generator(env, riders, results):
    """Generate new food orders during the simulation."""
    order_count = 0
    while True:
        yield env.timeout(random.uniform(*ORDER_INTERVAL))
        order_count += 1
        env.process(customer(env, f"Order-{order_count}", riders, results))

def run_simulation():
    """Run the full simulation and save results."""
    random.seed(42)
    env = simpy.Environment()
    riders = simpy.Resource(env, NUM_RIDERS)
    results = []
    
    env.process(order_generator(env, riders, results))
    env.run(until=SIM_TIME)

    df_results = pd.DataFrame(results)
    df_results.to_csv("simulation_results.csv", index=False)
    print("Simulation completed and results saved to 'simulation_results.csv'")

    # Display summary
    if not df_results.empty:
        avg_total = df_results["Total Time (min)"].mean()
        print(f"\nAverage Total Delivery Time: {avg_total:.2f} minutes")

        # Optional: visualize delivery time distribution
        plt.figure()
        plt.hist(df_results["Total Time (min)"], bins=8, edgecolor='black')
        plt.title("Delivery Time Distribution")
        plt.xlabel("Total Time (minutes)")
        plt.ylabel("Number of Deliveries")
        plt.show()

# MAIN EXECUTION
if __name__ == "__main__":
    print("Starting Food Delivery Dispatch System Simulation...")
    dataset_df = generate_dataset()
    print(dataset_df)
    run_simulation()
