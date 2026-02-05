import math
import pandas as pd
import sys
import os

# Add the parent directory to the path so we can import from core
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.elements import Signal_information, Node, Line, Network


def main():
    # Create the network
    # Get the path to nodes.json (in the resources folder or root)
    script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_path = os.path.join(script_dir, "resources", "nodes.json")
    
    # If not in resources, try root directory
    if not os.path.exists(json_path):
        json_path = os.path.join(script_dir, "nodes.json")
    
    network = Network(json_path)

    # Connect all elements
    network.connect()

    # Lists to store data for the dataframe
    path_strings = []
    latencies = []
    noise_powers = []
    snr_values = []

    # Signal power in Watts (1 mW = 0.001 W)
    signal_power = 0.001

    # Get all node labels
    node_labels = list(network.nodes.keys())

    # For all possible pairs of nodes
    for start_node in node_labels:
        for end_node in node_labels:
            # Skip if start and end are the same
            if start_node == end_node:
                continue
            
            # Find all paths between these two nodes
            paths = network.find_paths(start_node, end_node)
            
            # For each path
            for path in paths:
                # Create a signal with this path
                signal = Signal_information(signal_power, path.copy())
                
                # Propagate the signal through the network
                signal = network.propagate(signal)
                
                # Create path string (e.g., "A->B->C")
                path_string = "->".join(path)
                
                # Calculate SNR in dB: 10 * log10(signal_power / noise_power)
                snr_db = 10 * math.log10(signal.signal_power / signal.noise_power)
                
                # Store the results
                path_strings.append(path_string)
                latencies.append(signal.latency)
                noise_powers.append(signal.noise_power)
                snr_values.append(snr_db)

    # Create the pandas DataFrame
    df = pd.DataFrame({
        'Path': path_strings,
        'Latency (s)': latencies,
        'Noise Power (W)': noise_powers,
        'SNR (dB)': snr_values
    })

    # Display the dataframe
    print(df)
    
    # Draw the network
    network.draw()
    
    return df


if __name__ == "__main__":
    main()
