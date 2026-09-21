import os
import sys

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(base_dir)

import pandas as pd
from collections import defaultdict
from routing.routing_protocols import calc_shortest_path_using_djikstra
from routing.routing_protocols import calc_ecmp_paths

dataset_path = os.path.join(base_dir, 'datasets', 'traffic_amount.ods')

#associate traffic to links
def load_traffic_data(filepath=dataset_path):
    link_bandwidth=pd.read_excel(filepath)
    source=[]; dest=[]; traffic_demand=[]
    for row in link_bandwidth.itertuples():
        src=row.source_node.lower()
        dst=row.dest_node.lower()
        ul_dl_traffic=int(row.amount_of_data_perdirection_Gbps)*2
        source.append(src); dest.append(dst); traffic_demand.append(ul_dl_traffic)
    return source, dest, traffic_demand

def calculate_link_traffic_using_djikstra(network, source, dest, traffic_demand):
    link_traffic=defaultdict(int) #defaults to 0 for missing keys
    for src, dst, demand in zip(source, dest, traffic_demand):
        path = calc_shortest_path_using_djikstra(network, src, dst)
        print(path)
        for u, v in zip(path[:-1], path[1:]):#zip pairs two array by their index
                individual_links_in_route=tuple(sorted((u,v)))
                link_traffic[individual_links_in_route] += demand
        
    return link_traffic

def calculate_link_traffic_using_ecmp(network, source, dest, traffic_demand, route_fn):
    link_traffic = defaultdict(float)
    for src, dst, demand in zip(source, dest, traffic_demand):
        paths = calc_ecmp_paths(network, src, dst)
        share = demand / len(paths)
        for path in paths:
            for u, v in zip(path[:-1], path[1:]):
                link_traffic[tuple(sorted((u, v)))] += share
    return link_traffic
    