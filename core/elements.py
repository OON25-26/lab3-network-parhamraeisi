import json
import math
import matplotlib.pyplot as plt


class Signal_information:
    def __init__(self, signal_power, path):
        self.signal_power = float(signal_power)
        self.noise_power = 0.0
        self.latency = 0.0
        self.path = path
    
    def update_signal_power(self, increment):
        self.signal_power += float(increment)

    def update_noise_power(self, increment):
        self.noise_power += float(increment)

    def update_latency(self, increment):
        self.latency += float(increment)

    def update_path(self):
        self.path.pop(0)


class Node:
    def __init__(self, node_dict):
        self.label = node_dict['label']
        self.position = tuple(node_dict['position'])
        self.connected_nodes = node_dict['connected_nodes']
        self.successive = {}

    def propagate(self, signal_information):
        # Update path (remove current node)
        signal_information.update_path()

        # If there are more nodes to propagate to
        if len(signal_information.path) > 0:
           
            # Get the next node in the path
            next_node_label = signal_information.path[0]

            # Create a line label
            line_label = self.label + next_node_label

            # Get the line object and propagate
            next_line = self.successive[line_label]
            next_line.propagate(signal_information)
        
        return signal_information


class Line:
    def __init__(self, label, length):
        self.label = label
        self.length = float(length)
        self.successive = {}

    def latency_generation(self):
        speed_of_light = 3e8  # m/s (speed in vacuum)
        speed_in_fiber = (2/3) * speed_of_light  # 2/3 of vacuum speed
        latency = self.length / speed_in_fiber
        return latency

    def noise_generation(self, signal_power):
        noise_power = 1e-9 * signal_power * self.length 
        return noise_power

    def propagate(self, signal_information):
        # Generate latency and noise
        latency = self.latency_generation()
        noise_power = self.noise_generation(signal_information.signal_power)

        # Update signal information
        signal_information.update_latency(latency)
        signal_information.update_noise_power(noise_power)

        # Get the next node in the path
        next_node_label = self.label[1]
        next_node = self.successive[next_node_label]
        next_node.propagate(signal_information)

        return signal_information


class Network:
    def __init__(self, json_file):
        self.nodes = {}
        self.lines = {}

        # Step 1: Read the JSON file
        with open(json_file, 'r') as f:
            network_data = json.load(f)

        # Step 2: Create Node objects
        for node_label in network_data:
            # Get the node info from the JSON file
            node_info = network_data[node_label]

            # Add the node label to the dictionary
            node_info['label'] = node_label

            # Create a Node object and store it in the nodes dictionary
            self.nodes[node_label] = Node(node_info)

        # Step 3: Create Line objects
        for node_label in network_data:
            node_info = network_data[node_label]

            # For each connected node, create a Line object
            for connected_node_label in node_info['connected_nodes']:

                # Create a line label
                line_label = node_label + connected_node_label

                # Calculate the length of the line
                pos1 = network_data[node_label]['position']
                pos2 = network_data[connected_node_label]['position']

                x1, y1 = pos1
                x2, y2 = pos2
                length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

                # Create a Line object and store it in the lines dictionary
                self.lines[line_label] = Line(line_label, length)

    def connect(self):
        # Part 1: Connect Nodes to Lines
        # Each Node should know which Lines are connected to it
        for node_label, node in self.nodes.items():
            for connected_label in node.connected_nodes:
                line_label = node_label + connected_label
                node.successive[line_label] = self.lines[line_label]

        # Part 2: Connect Lines to Nodes
        # Each Line should know which Node it leads to
        for line_label, line in self.lines.items():
            destination_node_label = line_label[1]
            line.successive[destination_node_label] = self.nodes[destination_node_label]

    def find_paths(self, start_node_label, end_node_label):
        # To store all possible paths
        completed_paths = []

        # List of paths we are still exploring (start with the start node)
        paths_to_explore = [[start_node_label]]

        # Keep going until there are no more paths to explore
        while paths_to_explore:
            # Take the first path from the list
            current_path = paths_to_explore.pop(0)

            # Get the last node in the current path
            current_node_label = current_path[-1]

            # If we reached the end node, add the path to completed paths
            if current_node_label == end_node_label:
                completed_paths.append(current_path)
                continue

            # Get the current node object
            current_node = self.nodes[current_node_label]

            # Try extending the path to each connected node
            for next_node_label in current_node.connected_nodes:

                # Only if we haven't visited this node yet in the current path
                if next_node_label not in current_path:
                    # Create a new extended path
                    new_path = current_path + [next_node_label]
                    # Add the new path to the list of paths to explore
                    paths_to_explore.append(new_path)

        return completed_paths

    def propagate(self, signal_information):
        # Get the starting node from the path
        start_label = signal_information.path[0]
        start_node = self.nodes[start_label]
    
        # Start propagation from the first node
        start_node.propagate(signal_information)
    
        return signal_information

    def draw(self):
        # Create a figure
        plt.figure(figsize=(10, 8))
    
        # Draw lines first (so nodes appear on top)
        already_drawn = set()  # To avoid drawing same line twice
        for line_label, line in self.lines.items():
            # Get the two node labels
            node1_label = line_label[0]
            node2_label = line_label[1]
        
            # Check if we already drew this connection (AB and BA are same line)
            pair = tuple(sorted([node1_label, node2_label]))
            if pair in already_drawn:
                continue
            already_drawn.add(pair)
        
            # Get positions
            pos1 = self.nodes[node1_label].position
            pos2 = self.nodes[node2_label].position
        
            # Draw the line
            plt.plot([pos1[0], pos2[0]], [pos1[1], pos2[1]], 'b-', linewidth=1)
    
        # Draw nodes
        for node_label, node in self.nodes.items():
            x, y = node.position
            plt.plot(x, y, 'ro', markersize=10)  # Red dot
            plt.annotate(node_label, (x, y), textcoords="offset points", 
                         xytext=(5, 5), fontsize=12)
    
        plt.title("Network Topology")
        plt.xlabel("X Position (m)")
        plt.ylabel("Y Position (m)")
        plt.grid(True)
        plt.axis('equal')
        plt.show()
