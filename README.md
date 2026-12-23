
A Python-based simulation project investigating the power consumption of optical interconnect technologies in data-centre networks under different network configurations and traffic demands.

                                        Overview

As data-centre networks continue to demand higher transmission capacities, improving the energy efficiency of network infrastructure becomes increasingly important.

This project explores how optical interconnect technologies influence network power consumption. It models network topologies, generates traffic demands, applies routing algorithms and estimates power consumption using configurable device parameters.

The current implementation focuses on spine-leaf networks and compares pluggable optical transceivers with Co-Packaged Optics (CPO) at 400G and 800G capacities.

                                 Current Implementation

The simulation currently supports:

    Network topology: Spine-leaf architecture generated using NetworkX.

    Network configurations: Up to 8 spine switches and 32 leaf switches in the current experiments.

    Traffic generation: Traffic demands between leaf switches.

    Routing: Dijkstra-based shortest-path routing and Equal-Cost Multi-Path (ECMP).

    Power modelling: Optical interconnect power estimation using energy-per-bit parameters and switching ASIC baseline estimation.

    Results: Power consumption comparisons exported as CSV files.

Optical Interconnect Configurations

    Pluggable 400G: 30 pJ/bit

    CPO 400G: 6 pJ/bit

    Pluggable 800G: 18.75 pJ/bit

    CPO 800G: 6.75 pJ/bit

Device parameters are based on published technical information and vendor-reported figures. Some values are derived from reported power figures, while others represent vendor-reported upper bounds. They remain subject to further validation.

                                            Power Modelling

Optical interconnect power is estimated using:

                                            [P = R * E_b]

Where:

(P) represents power in watts.

(R) represents the traffic rate in bits per second.

(E_b) represents energy per bit in joules.

The total network power estimate combines:

Estimated optical interconnect power across network links.

Baseline switching ASIC power across network switches.

The model currently estimates power consumption in watts rather than energy consumption over a defined period.

Technologies Used

Python, NetworkX, NumPy, Pandas, Matplotlib, PyYAML and odfpy.

Project Structure
```text
Optical_Network_Simulation/
│
├── datasets/
│   ├── device_profile.yaml
│   └── traffic_amount.ods
│
├── energy_model/
│   └── energy_consumption_calc.py
│
├── routing/
│   └── routing_protocols.py
│
├── topology/
│   ├── generate_topology.py
│   ├── switch.py
│   ├── link.py
│   ├── network.py
│   └── visualizer.py
│
├── traffic/
│   └── traffic_generator.py
│
├── simulation_result/
│
├── main.py
├── associate_bandwidth_to_links.py
└── README.md
```
Running the Simulation

Clone the repository:

                        git clone https://github.com/uthman112/Optical_Network_Simulation.git
                                    cd Optical_Network_Simulation

Install the dependencies:

                            ip install networkx numpy pandas matplotlib pyyaml odfpy

Run the simulation:

                                             python main.py

Execution instructions and dependencies are subject to verification against the current repository.

Future Development

Further development will focus on:

Implementing additional network architectures, including fat-tree topologies.

Evaluating more routing algorithms and traffic distribution strategies.

Refining optical interconnect and switching ASIC power models.

Investigating link utilisation, congestion and network performance.

Comparing energy efficiency across different network architectures and routing approaches.

Author

Tijani Uthman Opeyemi

B.Sc. Telecommunication Science

Research Interests: Optical Networks, Integrated Photonics, Energy-Efficient Communication Systems and Next-Generation Wireless Communications.
