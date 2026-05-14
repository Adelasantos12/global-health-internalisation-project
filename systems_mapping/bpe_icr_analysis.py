"""
bpe_icr_analysis.py
====================
Bounded Pathway Enumeration with Impact and Control Reach (BPE-ICR)
Exploratory systems-structure analysis — Domestic Health Obligation Internalisation

Author: Adela Beatriz Santos Domínguez
        Global Health Centre, Geneva Graduate Institute
Date:   2026-05-14
Version: 0.1 (prototype)

IMPORTANT: This is exploratory systems-structure analysis, not causal identification.
All edge weights are researcher-assigned hypotheses. Results should be treated as
structural diagnostics that motivate further research, not as findings.

Usage:
    python bpe_icr_analysis.py
    python bpe_icr_analysis.py --max_length 4 --fragile_threshold 0.3 --start_node N01

Outputs (written to ./output/ directory):
    pathway_scores.csv       — All enumerated paths at L=2, 3, 4
    node_ir_cr_lps.csv       — Node Impact Reach, Control Reach, Leverage Point Score
    top_leverage_points.csv  — Top nodes by LPS at L=3
    feedback_pathways.csv    — Paths through feedback loops
    fragile_chains.csv       — Paths where weakest link < threshold
    summary_report.txt       — Human-readable summary
"""

import csv
import os
import argparse
from itertools import islice
from collections import defaultdict

# ---------------------------------------------------------------------------
# Configuration (all editable)
# ---------------------------------------------------------------------------
NODES_FILE = os.path.join(os.path.dirname(__file__), "nodes.csv")
EDGES_FILE = os.path.join(os.path.dirname(__file__), "edges.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

MAX_PATH_LENGTH = 4         # Maximum number of edges in any path
FRAGILE_THRESHOLD = 0.3     # Paths with min edge weight < this are flagged fragile
LPS_EPSILON = 0.001         # Prevents division by zero in LPS calculation
DEFAULT_START_NODE = "N01"  # Source node for pathway analysis (international obligation input)

# Known feedback loop node pairs (A, B) where A→B and B→A exist (directly or via loop)
# These are used to flag feedback-embedded pathways
FEEDBACK_LOOP_PAIRS = [
    ("N12", "N13"),  # FL-1: ICI → Durability → ICI
    ("N11", "N12"),  # FL-2: Regulatory Quality → ICI (part of larger loop)
    ("N10", "N06"),  # FL-3: Reporting → Engagement
    ("N14", "N05"),  # FL-4: Executive Discretion → Coordination
    ("N21", "N02"),  # FL-5: Obsolescence → Legal Anchoring
]


# ---------------------------------------------------------------------------
# Step 1: Load nodes and edges
# ---------------------------------------------------------------------------

def load_nodes(filepath):
    """Load nodes from CSV. Returns dict: node_id -> node_dict."""
    nodes = {}
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            nodes[row["node_id"]] = row
    return nodes


def load_edges(filepath):
    """
    Load edges from CSV.
    Returns:
        edges_list: list of edge dicts
        adj: adjacency dict {source: [(target, weight, edge_id, sign)]}
    """
    edges_list = []
    adj = defaultdict(list)
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_weight = float(row["intensity_numeric"])
            sign = row["sign"].strip().lower()

            # For pathway scoring: use absolute value
            # Ambivalent edges: conservative treatment (0.5 * abs)
            if sign == "ambivalent":
                weight = abs(raw_weight) * 0.5
            else:
                weight = abs(raw_weight)

            edge = {
                "edge_id": row["edge_id"],
                "source": row["source"],
                "target": row["target"],
                "sign": sign,
                "raw_weight": raw_weight,
                "weight": weight,
                "evidence_basis": row.get("evidence_basis", ""),
                "uncertainty_label": row.get("uncertainty_label", ""),
                "feedback_loop": row.get("feedback_loop", ""),
                "pathway_label": row.get("pathway_label", ""),
            }
            edges_list.append(edge)
            adj[row["source"]].append((row["target"], weight, row["edge_id"], sign))
    return edges_list, adj


# ---------------------------------------------------------------------------
# Step 2: Enumerate bounded paths (DFS)
# ---------------------------------------------------------------------------

def enumerate_paths(adj, start_node, max_length, all_nodes):
    """
    Enumerate all simple directed paths from start_node up to max_length edges.
    A simple path does not revisit nodes (prevents infinite loops).

    Yields:
        (path_nodes, path_edges, path_score, path_length)
        where:
          path_nodes  = list of node IDs
          path_edges  = list of (source, target, weight, edge_id, sign)
          path_score  = product of edge weights
          path_length = number of edges
    """
    # Stack: (current_node, visited_set, path_nodes, path_edges, cumulative_score)
    stack = [(start_node, {start_node}, [start_node], [], 1.0)]

    while stack:
        current, visited, path_nodes, path_edges, score = stack.pop()

        # Yield if we have at least 1 edge
        if len(path_edges) >= 1:
            yield (
                list(path_nodes),
                list(path_edges),
                score,
                len(path_edges),
            )

        # Continue if we haven't hit max_length
        if len(path_edges) < max_length:
            for (neighbor, weight, edge_id, sign) in adj.get(current, []):
                if neighbor not in visited:
                    new_score = score * weight
                    stack.append((
                        neighbor,
                        visited | {neighbor},
                        path_nodes + [neighbor],
                        path_edges + [(current, neighbor, weight, edge_id, sign)],
                        new_score,
                    ))


# ---------------------------------------------------------------------------
# Step 3: Flag feedback-embedded and fragile paths
# ---------------------------------------------------------------------------

def is_feedback_embedded(path_nodes, feedback_pairs):
    """
    Returns True if the path passes through any feedback loop pair (A, B)
    where both A and B appear in path_nodes.
    """
    node_set = set(path_nodes)
    for (a, b) in feedback_pairs:
        if a in node_set and b in node_set:
            return True
    return False


def get_fragile_score(path_edges, threshold=FRAGILE_THRESHOLD):
    """
    Returns min edge weight (fragile chain score).
    Flags as fragile if min < threshold.
    """
    if not path_edges:
        return 1.0, False
    min_w = min(abs(e[2]) for e in path_edges)
    return min_w, (min_w < threshold)


# ---------------------------------------------------------------------------
# Step 4: Compute IR, CR, LPS per node
# ---------------------------------------------------------------------------

def compute_ir_cr(paths, all_node_ids):
    """
    paths: list of (path_nodes, path_edges, path_score, path_length)
    Returns:
        ir: dict {node_id: total impact reach (sum of path scores for paths starting at node)}
        cr: dict {node_id: total control reach (sum of path scores for paths ending at node)}
    """
    ir = defaultdict(float)
    cr = defaultdict(float)

    for (path_nodes, path_edges, score, length) in paths:
        source = path_nodes[0]
        target = path_nodes[-1]
        ir[source] += score
        cr[target] += score

    return dict(ir), dict(cr)


def compute_lps(ir, cr, all_node_ids, epsilon=LPS_EPSILON):
    """
    Leverage Point Score = IR / (CR + epsilon)
    """
    lps = {}
    for node in all_node_ids:
        ir_val = ir.get(node, 0.0)
        cr_val = cr.get(node, 0.0)
        lps[node] = ir_val / (cr_val + epsilon)
    return lps


# ---------------------------------------------------------------------------
# Step 5: Write outputs
# ---------------------------------------------------------------------------

def write_pathway_scores(paths, output_dir, feedback_pairs, fragile_threshold):
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, "pathway_scores.csv")
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "path_id", "length", "path_string", "path_score",
            "fragile_chain_score", "is_fragile", "is_feedback_embedded",
            "edge_ids"
        ])
        for i, (path_nodes, path_edges, score, length) in enumerate(paths, 1):
            path_str = " -> ".join(path_nodes)
            fcs, is_fragile = get_fragile_score(path_edges, fragile_threshold)
            is_fb = is_feedback_embedded(path_nodes, feedback_pairs)
            edge_ids = "|".join(e[3] for e in path_edges)
            writer.writerow([
                f"P{i:04d}", length, path_str,
                f"{score:.6f}", f"{fcs:.4f}", is_fragile, is_fb, edge_ids
            ])
    print(f"  Written: {filepath}")
    return filepath


def write_node_ir_cr_lps(nodes, ir_by_length, cr_by_length, lps_by_length, output_dir):
    filepath = os.path.join(output_dir, "node_ir_cr_lps.csv")
    lengths = sorted(ir_by_length.keys())
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        header = ["node_id", "label", "category"]
        for L in lengths:
            header += [f"IR_L{L}", f"CR_L{L}", f"LPS_L{L}"]
        writer.writerow(header)
        for node_id, node_data in nodes.items():
            row = [node_id, node_data.get("label", ""), node_data.get("category", "")]
            for L in lengths:
                ir_val = ir_by_length[L].get(node_id, 0.0)
                cr_val = cr_by_length[L].get(node_id, 0.0)
                lps_val = lps_by_length[L].get(node_id, 0.0)
                row += [f"{ir_val:.6f}", f"{cr_val:.6f}", f"{lps_val:.4f}"]
            writer.writerow(row)
    print(f"  Written: {filepath}")
    return filepath


def write_top_leverage_points(nodes, lps_by_length, ir_by_length, cr_by_length,
                               output_dir, primary_length=3, top_n=10):
    filepath = os.path.join(output_dir, "top_leverage_points.csv")
    L = primary_length
    lps = lps_by_length.get(L, {})
    ranked = sorted(lps.items(), key=lambda x: x[1], reverse=True)[:top_n]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "rank", "node_id", "label", "category",
            f"LPS_L{L}", f"IR_L{L}", f"CR_L{L}",
            "interpretation"
        ])
        for rank, (node_id, lps_val) in enumerate(ranked, 1):
            node_data = nodes.get(node_id, {})
            ir_val = ir_by_length[L].get(node_id, 0.0)
            cr_val = cr_by_length[L].get(node_id, 0.0)
            interp = interpret_leverage(lps_val, ir_val, cr_val)
            writer.writerow([
                rank, node_id, node_data.get("label", ""),
                node_data.get("category", ""),
                f"{lps_val:.4f}", f"{ir_val:.6f}", f"{cr_val:.6f}", interp
            ])
    print(f"  Written: {filepath}")
    return filepath


def interpret_leverage(lps, ir, cr):
    if lps > 5.0 and ir > 0.5:
        return "High leverage: broad downstream reach with few upstream controls — candidate for targeted intervention"
    elif lps > 2.0:
        return "Moderate leverage: more downstream reach than upstream control"
    elif lps > 0.5:
        return "Balanced: moderate reach in both directions"
    elif cr > ir:
        return "High control: many upstream determinants — improving this node requires upstream changes first"
    else:
        return "Low overall connectivity"


def write_feedback_pathways(paths, output_dir, feedback_pairs):
    filepath = os.path.join(output_dir, "feedback_pathways.csv")
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "path_id", "length", "path_string", "path_score",
            "feedback_loop_nodes", "edge_ids"
        ])
        count = 0
        for i, (path_nodes, path_edges, score, length) in enumerate(paths, 1):
            if is_feedback_embedded(path_nodes, feedback_pairs):
                count += 1
                path_str = " -> ".join(path_nodes)
                edge_ids = "|".join(e[3] for e in path_edges)
                node_set = set(path_nodes)
                fb_nodes = "|".join(
                    f"{a}-{b}" for (a, b) in feedback_pairs
                    if a in node_set and b in node_set
                )
                writer.writerow([
                    f"FB{count:04d}", length, path_str,
                    f"{score:.6f}", fb_nodes, edge_ids
                ])
    print(f"  Written: {filepath} ({count} feedback-embedded paths)")
    return filepath


def write_fragile_chains(paths, output_dir, fragile_threshold):
    filepath = os.path.join(output_dir, "fragile_chains.csv")
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "path_id", "length", "path_string", "path_score",
            "fragile_chain_score", "weakest_edge", "edge_ids"
        ])
        count = 0
        for i, (path_nodes, path_edges, score, length) in enumerate(paths, 1):
            fcs, is_fragile = get_fragile_score(path_edges, fragile_threshold)
            if is_fragile:
                count += 1
                path_str = " -> ".join(path_nodes)
                edge_ids = "|".join(e[3] for e in path_edges)
                weakest = min(path_edges, key=lambda e: abs(e[2]))
                weakest_str = f"{weakest[3]} ({weakest[0]}->{weakest[1]}, w={weakest[2]:.3f})"
                writer.writerow([
                    f"FC{count:04d}", length, path_str,
                    f"{score:.6f}", f"{fcs:.4f}", weakest_str, edge_ids
                ])
    print(f"  Written: {filepath} ({count} fragile chains)")
    return filepath


def write_summary_report(nodes, edges_list, paths, ir_by_length, cr_by_length,
                          lps_by_length, output_dir, start_node, max_length, fragile_threshold):
    filepath = os.path.join(output_dir, "summary_report.txt")
    primary_L = min(3, max_length)
    lps = lps_by_length.get(primary_L, {})
    top5 = sorted(lps.items(), key=lambda x: x[1], reverse=True)[:5]
    ir_L = ir_by_length.get(primary_L, {})
    cr_L = cr_by_length.get(primary_L, {})

    # Count paths by length
    by_length = defaultdict(int)
    fb_count = 0
    fragile_count = 0
    for (pn, pe, sc, ln) in paths:
        by_length[ln] += 1
        if is_feedback_embedded(pn, FEEDBACK_LOOP_PAIRS):
            fb_count += 1
        _, is_frag = get_fragile_score(pe, fragile_threshold)
        if is_frag:
            fragile_count += 1

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("=" * 70 + "\n")
        f.write("BPE-ICR ANALYSIS — SUMMARY REPORT\n")
        f.write("Domestic Health Obligation Internalisation System\n")
        f.write(f"Analysis date: 2026-05-14 | Version: 0.1\n")
        f.write("=" * 70 + "\n\n")

        f.write("EPISTEMOLOGICAL CAUTION\n")
        f.write("-" * 40 + "\n")
        f.write("All edge weights are researcher-assigned hypotheses.\n")
        f.write("Results are structural diagnostics, not causal findings.\n")
        f.write("Do not interpret as predictions or policy recommendations.\n\n")

        f.write("GRAPH STRUCTURE\n")
        f.write("-" * 40 + "\n")
        f.write(f"  Nodes:              {len(nodes)}\n")
        f.write(f"  Edges:              {len(edges_list)}\n")
        f.write(f"  Start node:         {start_node}\n")
        f.write(f"  Max path length:    {max_length} edges\n")
        f.write(f"  Fragile threshold:  {fragile_threshold}\n\n")

        f.write("PATH ENUMERATION\n")
        f.write("-" * 40 + "\n")
        total_paths = sum(by_length.values())
        for L in sorted(by_length.keys()):
            f.write(f"  Length {L}: {by_length[L]:5d} paths\n")
        f.write(f"  Total:  {total_paths:5d} paths\n")
        f.write(f"  Feedback-embedded: {fb_count}\n")
        f.write(f"  Fragile (min w < {fragile_threshold}): {fragile_count}\n\n")

        f.write(f"TOP LEVERAGE POINTS (LPS at L={primary_L})\n")
        f.write("-" * 40 + "\n")
        f.write(f"  {'Rank':<5} {'Node':<8} {'Label':<30} {'LPS':>8} {'IR':>8} {'CR':>8}\n")
        for rank, (nid, lps_val) in enumerate(top5, 1):
            label = nodes.get(nid, {}).get("label", "")[:28]
            ir_val = ir_L.get(nid, 0.0)
            cr_val = cr_L.get(nid, 0.0)
            f.write(f"  {rank:<5} {nid:<8} {label:<30} {lps_val:>8.3f} {ir_val:>8.4f} {cr_val:>8.4f}\n")

        f.write("\n")
        f.write("INTERPRETATION GUIDE\n")
        f.write("-" * 40 + "\n")
        f.write("  LPS > 5.0:  High leverage candidate\n")
        f.write("  LPS 2-5:    Moderate leverage\n")
        f.write("  LPS < 0.5:  High control (upstream-dependent)\n")
        f.write("  Fragile:    End-to-end effect constrained by weakest link\n")
        f.write("  Feedback:   Path passes through a reinforcing or balancing loop\n\n")

        f.write("FILES GENERATED\n")
        f.write("-" * 40 + "\n")
        for fn in ["pathway_scores.csv", "node_ir_cr_lps.csv",
                   "top_leverage_points.csv", "feedback_pathways.csv",
                   "fragile_chains.csv", "summary_report.txt"]:
            f.write(f"  output/{fn}\n")

        f.write("\n" + "=" * 70 + "\n")
        f.write("All assumptions documented in BPE_ICR_METHOD_NOTE.md\n")
        f.write("All edge weights editable in edges.csv\n")
        f.write("=" * 70 + "\n")

    print(f"  Written: {filepath}")
    return filepath


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="BPE-ICR: Bounded Pathway Enumeration with Impact and Control Reach"
    )
    parser.add_argument(
        "--max_length", type=int, default=MAX_PATH_LENGTH,
        help=f"Maximum path length in edges (default: {MAX_PATH_LENGTH})"
    )
    parser.add_argument(
        "--fragile_threshold", type=float, default=FRAGILE_THRESHOLD,
        help=f"Minimum edge weight below which a chain is flagged fragile (default: {FRAGILE_THRESHOLD})"
    )
    parser.add_argument(
        "--start_node", type=str, default=DEFAULT_START_NODE,
        help=f"Source node for pathway analysis (default: {DEFAULT_START_NODE})"
    )
    args = parser.parse_args()

    print("\n" + "=" * 60)
    print("BPE-ICR Analysis — Domestic Health Obligation Internalisation")
    print("=" * 60)
    print(f"\nSettings:")
    print(f"  Max path length:    {args.max_length}")
    print(f"  Fragile threshold:  {args.fragile_threshold}")
    print(f"  Start node:         {args.start_node}")
    print(f"  Output directory:   {OUTPUT_DIR}")

    # Load data
    print("\n[1/6] Loading graph data...")
    nodes = load_nodes(NODES_FILE)
    edges_list, adj = load_edges(EDGES_FILE)
    print(f"  Nodes loaded: {len(nodes)}")
    print(f"  Edges loaded: {len(edges_list)}")

    if args.start_node not in nodes:
        print(f"\nERROR: Start node '{args.start_node}' not found in nodes.csv")
        print(f"Available nodes: {', '.join(sorted(nodes.keys()))}")
        return

    # Enumerate paths
    print(f"\n[2/6] Enumerating bounded paths from {args.start_node} (L≤{args.max_length})...")
    all_paths = list(enumerate_paths(adj, args.start_node, args.max_length, set(nodes.keys())))
    print(f"  Total paths found: {len(all_paths)}")

    # Compute IR/CR/LPS at each length
    print("\n[3/6] Computing Impact Reach, Control Reach, and LPS...")
    ir_by_length = {}
    cr_by_length = {}
    lps_by_length = {}
    for L in range(1, args.max_length + 1):
        paths_at_L = [(pn, pe, sc, ln) for (pn, pe, sc, ln) in all_paths if ln <= L]
        ir, cr = compute_ir_cr(paths_at_L, set(nodes.keys()))
        lps = compute_lps(ir, cr, set(nodes.keys()))
        ir_by_length[L] = ir
        cr_by_length[L] = cr
        lps_by_length[L] = lps
        top_node = max(lps.items(), key=lambda x: x[1])[0] if lps else "—"
        print(f"  L≤{L}: {len(paths_at_L)} paths | top LPS node: {top_node} ({lps.get(top_node,0):.3f})")

    # Write outputs
    print("\n[4/6] Writing output tables...")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    write_pathway_scores(all_paths, OUTPUT_DIR, FEEDBACK_LOOP_PAIRS, args.fragile_threshold)
    write_node_ir_cr_lps(nodes, ir_by_length, cr_by_length, lps_by_length, OUTPUT_DIR)
    write_top_leverage_points(
        nodes, lps_by_length, ir_by_length, cr_by_length,
        OUTPUT_DIR, primary_length=min(3, args.max_length)
    )
    write_feedback_pathways(all_paths, OUTPUT_DIR, FEEDBACK_LOOP_PAIRS)
    write_fragile_chains(all_paths, OUTPUT_DIR, args.fragile_threshold)

    print("\n[5/6] Writing summary report...")
    write_summary_report(
        nodes, edges_list, all_paths,
        ir_by_length, cr_by_length, lps_by_length,
        OUTPUT_DIR, args.start_node, args.max_length, args.fragile_threshold
    )

    print("\n[6/6] Done.")
    print("\n" + "=" * 60)
    print("EPISTEMOLOGICAL REMINDER")
    print("=" * 60)
    print("All edge weights are researcher-assigned hypotheses.")
    print("Results are structural diagnostics, not causal findings.")
    print("See BPE_ICR_METHOD_NOTE.md for full assumptions documentation.")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
