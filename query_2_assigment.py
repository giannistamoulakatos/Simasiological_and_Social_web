import networkx as nx
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Δημιουργία γράφου
file1=pd.read_csv('Ego.csv')
file2=pd.read_csv('users_friends.csv')

edge_list=[['thomas_nikolaou','ftenergy'],['thomas_nikolaou','gas_trading']]


Graph_friends=nx.from_edgelist(edge_list)

#Υπολογισμός μετρικών του γράφου

print('Αριθμός Κόμβων= ',Graph_friends.number_of_nodes())
print('Αριθμός ακμών= ',Graph_friends.number_of_edges())
avg=nx.average_shortest_path_length(Graph_friends)
print('Μέσο μήκος μονοπατιού= ',avg)
avg_cls=nx.average_clustering(Graph_friends)
print('Συντελεστής συσταδοποίησης= ',avg_cls)
avg_degree=2*Graph_friends.number_of_nodes()/Graph_friends.number_of_edges()
print('Ο μέσος βαθμός είναι= ',avg_degree)

#εύρεση βαθμών

degrees=Graph_friends.degree()
degrees_num=[item[1]for item in degrees]
mean_degree=np.mean(degrees_num)
print('Βαθμοί= ',mean_degree)
plt.figure()
plt.hist(degrees, bins='auto')
plt.title("degrres")
plt.xlabel('Degree')
plt.ylabel('Frequency')
plt.show()

#Οπτικοποίηση γράφου

pos=nx.spring_layout(Graph_friends)

plt.figure()
nodes=nx.draw_networkx_nodes(Graph_friends,pos,alpha=0.8)
nodes.set_edgecolor('k')
nx.draw_networkx_labels(Graph_friends,pos,font_size=8)
nx.draw_networkx_edges(Graph_friends,pos,width=1.0,alpha=0.2)
plt.show()