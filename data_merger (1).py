import pandas as pd

# =========================
# 1. FILE PATHS
# =========================
NODES_FILE = "peshawar_nodes.csv"
EDGES_FILE = "peshawar_edges.csv"
OUTPUT_FILE = "peshawar_road_network_merged.csv"

# =========================
# 2. LOAD DATA
# =========================
nodes = pd.read_csv(NODES_FILE)
edges = pd.read_csv(EDGES_FILE)

# =========================
# 3. BASIC SANITY CHECKS
# =========================
required_node_cols = {"osmid", "x", "y"}
required_edge_cols = {"u", "v"}

if not required_node_cols.issubset(nodes.columns):
    raise ValueError(f"Nodes CSV missing columns: {required_node_cols - set(nodes.columns)}")

if not required_edge_cols.issubset(edges.columns):
    raise ValueError(f"Edges CSV missing columns: {required_edge_cols - set(edges.columns)}")

# =========================
# 4. PREPARE NODE TABLES
# =========================
nodes_src = nodes.rename(columns={
    "osmid": "u",
    "x": "u_x",
    "y": "u_y",
    "geometry": "u_geometry"
})

nodes_dst = nodes.rename(columns={
    "osmid": "v",
    "x": "v_x",
    "y": "v_y",
    "geometry": "v_geometry"
})

# =========================
# 5. MERGE SOURCE NODE
# =========================
merged = edges.merge(
    nodes_src[["u", "u_x", "u_y", "u_geometry"]],
    on="u",
    how="left"
)

# =========================
# 6. MERGE TARGET NODE
# =========================
merged = merged.merge(
    nodes_dst[["v", "v_x", "v_y", "v_geometry"]],
    on="v",
    how="left"
)

# =========================
# 7. VALIDATION (CRITICAL)
# =========================
missing_u = merged["u_x"].isna().sum()
missing_v = merged["v_x"].isna().sum()

if missing_u > 0 or missing_v > 0:
    raise RuntimeError(
        f"Graph integrity error:\n"
        f"Edges with missing source nodes: {missing_u}\n"
        f"Edges with missing target nodes: {missing_v}"
    )

# =========================
# 8. OPTIONAL CLEANUP
# =========================
# Reorder columns for readability
preferred_order = [
    "u", "v", "key", "osmid", "highway", "name",
    "oneway", "length", "geometry",
    "u_x", "u_y", "u_geometry",
    "v_x", "v_y", "v_geometry"
]

final_cols = [c for c in preferred_order if c in merged.columns] + \
             [c for c in merged.columns if c not in preferred_order]

merged = merged[final_cols]

# =========================
# 9. SAVE RESULT
# =========================
merged.to_csv(OUTPUT_FILE, index=False)

print("✅ Merge completed successfully")
print(f"📁 Output file: {OUTPUT_FILE}")
print(f"🛣️ Total road segments: {len(merged)}")
