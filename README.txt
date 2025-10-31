# Food Delivery Dispatch System Simulation

## Project Overview

The **Food Delivery Dispatch System** is a simulation of an online food delivery platform that connects **customers**, **restaurants**, and **delivery riders**. The system models how orders are dispatched to riders, tracks delivery progress, and measures key performance metrics such as **delivery time**, **rider utilization**, and **system throughput**.

This project is designed for performance analysis and decision support in real-world scenarios, like managing busy delivery operations in cities such as Colombo, Kandy, and Galle.

---

## Features

- Automatically generates a **dataset of customer orders** (`food_delivery_dataset.csv`).  
- Simulates **rider assignment and delivery process** using `SimPy`.  
- Tracks metrics including:
  - Wait time for orders
  - Delivery duration
  - Total delivery time  
- Outputs results to **`simulation_results.csv`**.  
- Optional histogram visualization of delivery times using `matplotlib`.  

---

## Dataset Description

The dataset contains **randomly generated food orders** with the following fields:

| Column                        | Description                                                       |
|------------------------------|-------------------------------------------------------------|
| Order ID                      | Unique identifier for each order                           |
| Restaurant                    | Name of the restaurant preparing the orer            |
| Customer Location        | City of the customer (e.g., Colombo, Kandy)       |
| Distance (km)               | Distance between restaurant and customer           |
| Preparation Time (min)  | Time needed to prepare the order                        |
| Order Time (min)          | Time when the order is placed (simulation minute)|

Sample dataset includes 10 records, generated automatically when running the script.

---

## Installation Requirements

- Python 3.8 or above
- Packages:
```bash
pip install simpy pandas matplotlib
