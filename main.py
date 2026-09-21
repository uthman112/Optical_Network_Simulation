import topology.generate_topology as generate_topology
import routing.routing_protocols as routing_protocols
import topology.visualizer as visualizer
import traffic.traffic_generator as generate_spine_leaf_traffic
import energy_model.energy_consumption_calc as energy_consumption_calculator_in_watts
import pandas as pd
import os


'''
for node, data in my_net.graph.nodes(data=True):
    print(node, '-->', data)
for i, l in enumerate(my_net.links()):
    print(f"link{i}: connects {l.node_a} to {l.node_b}")
   

switch_ids=list(my_net.graph.nodes)


    

#for node,data in my_net.graph.nodes(data=True):
#    switch_ids.append(node)

print(switch_ids)
route=routing_protocols.calc_shortest_path_using_djikstra(my_net, switch_ids[2],switch_ids[-1])
print(route)
visualizer.visualize_topology(my_net)
'''



'''-----------------------------break--------------------------------------------------------'''
optical_interconnects=['pluggable_400G', 'cpo_400G', 'pluggable_800G', 'cpo_800G']
optical_interconnects_and_total_power_consumed={}
result_lists=[]
num_of_spines=0
num_of_leaves=0
for optical_interconnect_technologies in optical_interconnects:
    i=0
    my_net, link_traffic, link_power, single_switch_asic_power, total_network_asic_power, total_power_consumption_in_network=generate_topology.generate_topology_and_return_power_consumption('spine_leaf',8,32,optical_interconnect_technologies,50)
    print("\nAccumulated Link Traffic (Gbps):")
    for link, traffic in link_traffic.items():
        print(f"Link {link}: {traffic} Gbps")

    print("\nPer-Link Power Consumption (Watts):")
    for link, power in link_power.items():
        print(f"Link {link}: {power:.4f} W")


    for node, data in my_net.graph.nodes(data=True):
        i+=1
        switch=my_net.get_switch(node)
        switch_profile=switch.profile
    print(f"\nASIC baseline power consumption for a single switch per Tbps is {single_switch_asic_power:.4f}W")
    print(f"Baseline power consumption for all nodes in the netowrk is {total_network_asic_power:.4f}W")
    print(f"\nTotal energy consumption in this spine-leaf topology with {i} nodes utilizing {switch_profile} is {total_power_consumption_in_network:.4f}W")
    optical_interconnects_and_total_power_consumed[switch_profile]=round(total_power_consumption_in_network,4)
    avg_per_link_power=sum(link_power.values())/len(link_power.values())
    total_link_power=sum(link_power.values())
    result_lists.append({
        "Technology": switch_profile,
        "Avg. Per-Link Power (W)": round(avg_per_link_power,4),
        "Total Link Power (W)": round(total_link_power,4),
        "Node Baseline Power (W)": round(total_network_asic_power,4),
        "Total Network Power (W)": round(total_power_consumption_in_network,4),
    })
    
print(optical_interconnects_and_total_power_consumed)
for node, data in my_net.graph.nodes(data=True):
    switch=my_net.get_switch(node)
    if switch.role=='spine':
        num_of_spines+=1
    elif switch.role=='leaf':
        num_of_leaves+=1
df=pd.DataFrame(list(result_lists))#write to simulation_result/
result_csv_file=f"simulation_result/spine_leaf_djikstra_simulation/optical_interconnect_simulation_breakdown_for_{num_of_spines}_spine_{num_of_leaves}_leaves.csv"
df.to_csv(result_csv_file, index=False)
print(f"\nCreated a breakdown of the results in simulation_result/optical_interconnect_simulation_breakdown_for_{num_of_spines}_spine_{num_of_leaves}_leaves.csv")


'------------------Calculate the power saved for the different technologies at same bandwidth----------'
df = pd.read_csv(result_csv_file)
df_indexed=df.set_index("Technology")
pow_pluggable_400=df_indexed.loc["pluggable_400G", "Total Network Power (W)"].item()
pow_cpo_400=df_indexed.loc["cpo_400G", "Total Network Power (W)"].item()
pow_pluggable_800=df_indexed.loc["pluggable_800G", "Total Network Power (W)"].item()
pow_cpo_800=df_indexed.loc["cpo_800G", "Total Network Power (W)"].item()
power_saved_400=((pow_pluggable_400-pow_cpo_400)/pow_pluggable_400)*100
power_saved_800=((pow_pluggable_800-pow_cpo_800)/pow_pluggable_800)*100
power_saved_trend={
    "Topology": f"{num_of_spines} spine, {num_of_leaves} leaf",
    "Nodes": num_of_spines + num_of_leaves,
    "400G savings %": f"{power_saved_400:.2f}",
    "800G savings %": f"{power_saved_800:.2f}",
}
output_csv_file = "simulation_result/spine_leaf_djikstra_simulation/power_saved_trend.csv"
pd.DataFrame([power_saved_trend]).to_csv(output_csv_file, mode='a', header=not os.path.exists(output_csv_file), index=False)

