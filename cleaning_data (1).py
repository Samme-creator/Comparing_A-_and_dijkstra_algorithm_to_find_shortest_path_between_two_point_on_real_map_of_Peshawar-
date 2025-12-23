import pandas as pd
import networkx as nx

# =========================
# 1. FILE PATHS
# =========================
INPUT_FILE = "peshawar_road_network_merged.csv"
CLEAN_FILE = "peshawar_road_network_clean.csv"

# =========================
# 2. LOAD DATA (SAFE)
# =========================
df = pd.read_csv(INPUT_FILE, low_memory=False)
print("Loaded edges:", len(df))

# =========================
# 3. REQUIRED COLUMN CHECK
# =========================
required_cols = {
    "u", "v", "length",
    "oneway", "reversed",
    "u_x", "u_y",
    "v_x", "v_y"
}


missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

# =========================
# 4. DROP INVALID NODE IDS
# =========================
df = df.dropna(subset=["u", "v"])

# =========================
# 5. REMOVE SELF LOOPS
# =========================
df = df[df["u"] != df["v"]]

# =========================
# 6. FIX REVERSED EDGES
# =========================
reversed_mask = df["reversed"] == True
df.loc[reversed_mask, ["u", "v"]] = df.loc[
    reversed_mask, ["v", "u"]
].values

# =========================
# 7. CLEAN EDGE WEIGHTS
# =========================
df["length"] = pd.to_numeric(df["length"], errors="coerce")
df = df[df["length"] > 0]

# =========================
# 8. NORMALIZE ONEWAY
# =========================
df["oneway"] = df["oneway"].astype(str).str.upper()
df["is_oneway"] = df["oneway"] == "TRUE"

# =========================
# 9. BUILD NODE TABLE (CORRECT WAY)
# =========================
nodes_u = df[["u", "u_x", "u_y"]].rename(
    columns={"u": "node", "u_x": "x", "u_y": "y"}
)

nodes_v = df[["v", "v_x", "v_y"]].rename(
    columns={"v": "node", "v_x": "x", "v_y": "y"}
)

nodes = pd.concat([nodes_u, nodes_v], ignore_index=True)

# Drop rows with missing coordinates or IDs
nodes = nodes.dropna(subset=["node", "x", "y"])

# Enforce correct dtypes
nodes["node"] = nodes["node"].astype(int)
nodes["x"] = nodes["x"].astype(float)
nodes["y"] = nodes["y"].astype(float)

nodes = nodes.drop_duplicates(subset="node")

print("Unique nodes:", len(nodes))

# =========================
# 10. BUILD DIRECTED GRAPH
# =========================
G = nx.DiGraph()

# Add nodes
for _, row in nodes.iterrows():
    G.add_node(
        row["node"],
        x=row["x"],
        y=row["y"]
    )

# Add edges
for _, row in df.iterrows():
    u = int(row["u"])
    v = int(row["v"])
    w = float(row["length"])

    G.add_edge(u, v, weight=w)

    if not row["is_oneway"]:
        G.add_edge(v, u, weight=w)

# =========================
# 11. FINAL VALIDATION
# =========================
if G.number_of_nodes() == 0:
    raise RuntimeError("No nodes created")

if G.number_of_edges() == 0:
    raise RuntimeError("No edges created")

# =========================
# 12. SAVE CLEAN DATA
# =========================
df.to_csv(CLEAN_FILE, index=False)

print("✅ Cleaning complete")
print("📁 Clean CSV:", CLEAN_FILE)
print("🟢 Nodes:", G.number_of_nodes())
print("🛣️ Directed edges:", G.number_of_edges())
