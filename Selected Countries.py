
# Import NetworkX for creating and managing graphs
import networkx as nx

# Import Matplotlib for visualising the graph
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. CREATE THE GRAPH
# --------------------------------------------------

# Create an undirected graph
G = nx.Graph()


# --------------------------------------------------
# 2. ADD NODES (COUNTRIES)
# --------------------------------------------------

# Each country represents a node in the graph
G.add_nodes_from([
    'India', 'Israel', 'Iran', 'Armenia',
    'Azerbaijan', 'Turkey', 'Pakistan'
])


# --------------------------------------------------
# 3. ADD EDGES (RELATIONSHIPS)
# --------------------------------------------------

# Edges represent connections between countries
# At this stage, we add all relationships without
# assigning any particular colour to them.

G.add_edges_from([
    ('Israel', 'India'),
    ('India', 'Pakistan'),
    ('India', 'Armenia'),
    ('India', 'Azerbaijan'),
    ('Israel', 'Iran'),
    ('Israel', 'Azerbaijan'),
    ('Israel', 'Turkey'),
    ('Israel', 'Pakistan'),
    ('Iran', 'Azerbaijan'),
    ('Armenia', 'Azerbaijan'),
    ('Armenia', 'Turkey'),
    ('Turkey', 'Azerbaijan'),
    ('Turkey', 'Pakistan'),
    ('Azerbaijan', 'Pakistan')
])


# --------------------------------------------------
# 4. DETERMINE NODE POSITIONS
# --------------------------------------------------

# spring_layout() automatically arranges nodes
# using a force-directed algorithm.
#
# seed=42 ensures that the same layout is generated
# every time the code is executed.

pos = nx.spring_layout(G, seed=42)


# --------------------------------------------------
# 5. DRAW NODES
# --------------------------------------------------

# Draw the countries as circular nodes
nx.draw_networkx_nodes(
    G,
    pos,
    node_color='grey',      # Colour of the nodes
    node_size=1800,         # Size of the nodes
    edgecolors='black'      # Border colour of the nodes
)


# --------------------------------------------------
# 6. DRAW NODE LABELS
# --------------------------------------------------

# Display country names inside their respective nodes
nx.draw_networkx_labels(
    G,
    pos,
    font_size=9,            # Font size of country names
    font_weight='bold'      # Make country names bold
)


# --------------------------------------------------
# 7. DEFINE BLUE EDGES
# --------------------------------------------------

# These edges represent relationships classified
# as positive or cooperative in this example.

blue_edges = [
    ('India', 'Israel'),
    ('India', 'Armenia'),
    ('Iran', 'Armenia'),
    ('Turkey', 'Pakistan'),
    ('Turkey', 'Azerbaijan'),
    ('Pakistan', 'Azerbaijan'),
    ('Israel', 'Azerbaijan'),
    ('Israel', 'Armenia')
]


# Draw the blue edges
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=blue_edges,    # Edges to be drawn
    edge_color='blue',      # Colour of the edges
    width=2.5               # Thickness of the edges
)


# --------------------------------------------------
# 8. DEFINE RED EDGES
# --------------------------------------------------

# These edges represent relationships classified
# as tense or adversarial in this example.

red_edges = [
    ('India', 'Pakistan'),
    ('Azerbaijan', 'Armenia'),
    ('Iran', 'Israel'),
    ('Turkey', 'Armenia'),
    ('Pakistan', 'Israel')
]


# Draw the red edges
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=red_edges,
    edge_color='red',
    width=2.5
)


# --------------------------------------------------
# 9. GRAPH TITLE AND DISPLAY SETTINGS
# --------------------------------------------------

# Add a title to the graph
plt.title("International Relations Network")

# Remove the X and Y axes
plt.axis('off')

# Display the final graph
plt.show()


# --------------------------------------------------
# 10. DISPLAY GRAPH INFORMATION
# --------------------------------------------------

# Print all countries (nodes)
print("Countries:", list(G.nodes()))

# Print all connections (edges)
print("Connections:", list(G.edges()))

# Print the total number of countries
print("Total countries:", G.number_of_nodes())

# Print the total number of connections
print("Total connections:", G.number_of_edges())
