import csv
import json

nodes = []
with open('systems_mapping/nodes.csv', mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    ir_scores = {
        'N02': 3.599, 'N14': 2.778, 'N05': 2.234, 'N11': 1.620, 'N09': 1.310, 'N03': 1.500
    }
    for row in reader:
        ir = ir_scores.get(row['node_id'], 1.0)
        nodes.append({
            "id": row['node_id'],
            "label": row['label'],
            "category": row['category'],
            "ir": ir
        })

links = []
with open('systems_mapping/edges.csv', mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        links.append({
            "source": row['source'],
            "target": row['target'],
            "value": abs(float(row['intensity_numeric']))
        })

graph_data = {"nodes": nodes, "links": links}
print(json.dumps(graph_data, indent=2))
