# audit_generated_bpmn.py
import xml.etree.ElementTree as ET
import os

filepath = "DELIVERABLES/TEMPORARY/PROSES-O2A-LAYANAN-INTERNET.bpmn"
assert os.path.exists(filepath), f"File {filepath} does not exist!"

tree = ET.parse(filepath)
root = tree.getroot()

ns = {
    'bpmn': 'http://www.omg.org/spec/BPMN/20100524/MODEL',
    'bpmndi': 'http://www.omg.org/spec/BPMN/20100524/DI',
    'dc': 'http://www.omg.org/spec/DD/20100524/DC',
    'di': 'http://www.omg.org/spec/DD/20100524/DI'
}

print(f"Loaded XML successfully. Root tag: {root.tag}")

# 1. Collaboration & Pools
collab = root.find('bpmn:collaboration', ns)
assert collab is not None, "Collaboration missing"
participants = collab.findall('bpmn:participant', ns)
print(f"Total Participants (Pools): {len(participants)}")
for p in participants:
    print(f"  - {p.attrib['id']}: {p.attrib['name']} (ref: {p.attrib.get('processRef')})")

message_flows = collab.findall('bpmn:messageFlow', ns)
print(f"Total Message Flows: {len(message_flows)}")

# 2. Processes
processes = root.findall('bpmn:process', ns)
print(f"Total Processes: {len(processes)}")

all_flow_nodes = {}
proc_nodes = {}
proc_flows = {}

for proc in processes:
    pid = proc.attrib['id']
    proc_nodes[pid] = set()
    proc_flows[pid] = []

    # Check lanes
    lane_set = proc.find('bpmn:laneSet', ns)
    if lane_set is not None:
        lanes = lane_set.findall('bpmn:lane', ns)
        print(f"Process {pid} has {len(lanes)} lanes:")
        for lane in lanes:
            fn_refs = lane.findall('bpmn:flowNodeRef', ns)
            print(f"    Lane {lane.attrib['id']} ({lane.attrib['name']}): {len(fn_refs)} nodes")

    for elem in proc:
        tag = elem.tag.split('}')[-1]
        if tag in ['laneSet']:
            continue
        eid = elem.attrib.get('id')
        if tag == 'sequenceFlow':
            src = elem.attrib['sourceRef']
            tgt = elem.attrib['targetRef']
            proc_flows[pid].append((eid, src, tgt, elem.attrib.get('name')))
        else:
            proc_nodes[pid].add(eid)
            all_flow_nodes[eid] = (pid, tag, elem.attrib.get('name', ''))

print(f"\nTotal Flow Nodes across all processes: {len(all_flow_nodes)}")

# 3. Rule Checks
# Rule A: Sequence Flow only connects within the same Process
sq_violations = 0
for pid, flows in proc_flows.items():
    for eid, src, tgt, name in flows:
        src_proc = all_flow_nodes.get(src, (None,))[0]
        tgt_proc = all_flow_nodes.get(tgt, (None,))[0]
        if src_proc != pid or tgt_proc != pid:
            print(f"VIOLATION: Sequence Flow {eid} crosses process! src_proc={src_proc}, tgt_proc={tgt_proc}, flow_proc={pid}")
            sq_violations += 1
assert sq_violations == 0, f"Found {sq_violations} sequence flow violations!"
print("RULE A PASSED: All Sequence Flows stay strictly within their own Process/Pool.")

# Rule B: Message Flow connects across different Pools
mf_violations = 0
for mf in message_flows:
    mid = mf.attrib['id']
    src = mf.attrib['sourceRef']
    tgt = mf.attrib['targetRef']
    src_proc = all_flow_nodes.get(src, (None,))[0]
    tgt_proc = all_flow_nodes.get(tgt, (None,))[0]
    if src_proc == tgt_proc or src_proc is None or tgt_proc is None:
        print(f"VIOLATION: Message Flow {mid} has invalid endpoints! src={src}({src_proc}), tgt={tgt}({tgt_proc})")
        mf_violations += 1
assert mf_violations == 0, f"Found {mf_violations} message flow violations!"
print("RULE B PASSED: All Message Flows connect strictly across different Pools.")

# Rule C: Reachability and Deadlock Check per Process
for pid, nodes in proc_nodes.items():
    flows = proc_flows[pid]
    start_nodes = [nid for nid in nodes if all_flow_nodes[nid][1] == 'startEvent']
    end_nodes = [nid for nid in nodes if all_flow_nodes[nid][1] == 'endEvent']

    print(f"\n--- Checking Process {pid} ---")
    print(f"  Starts: {start_nodes}")
    print(f"  Ends: {end_nodes}")

    # Reachable from start
    reachable_from_start = set(start_nodes)
    queue = list(start_nodes)

    # Check boundary events attached to tasks
    boundary_events = {}
    proc_elem = root.find(f".//bpmn:process[@id='{pid}']", ns)
    if proc_elem is not None:
        for elem in proc_elem:
            if elem.tag.endswith('boundaryEvent'):
                bid = elem.attrib['id']
                attached = elem.attrib['attachedToRef']
                boundary_events[bid] = attached

    while queue:
        curr = queue.pop(0)
        # If curr is reached, any boundary event attached to it is also reached
        for bid, attached in boundary_events.items():
            if attached == curr and bid not in reachable_from_start:
                reachable_from_start.add(bid)
                queue.append(bid)
        for _, u, v, _ in flows:
            if u == curr and v not in reachable_from_start:
                reachable_from_start.add(v)
                queue.append(v)

    unreachable = nodes - reachable_from_start
    assert len(unreachable) == 0, f"Process {pid} has unreachable nodes from start: {unreachable}"
    print(f"  Reachable from start: 100% ({len(nodes)} nodes, 0 unreachable)")

    # Can reach end
    can_reach_end = set(end_nodes)
    queue = list(end_nodes)
    while queue:
        curr = queue.pop(0)
        # If boundary event can reach end, attached task can also reach end
        for bid, attached in boundary_events.items():
            if bid == curr and attached not in can_reach_end:
                can_reach_end.add(attached)
                queue.append(attached)
        for _, u, v, _ in flows:
            if v == curr and u not in can_reach_end:
                can_reach_end.add(u)
                queue.append(u)

    cannot_reach_end = nodes - can_reach_end
    assert len(cannot_reach_end) == 0, f"Process {pid} has nodes that cannot reach end: {cannot_reach_end}"
    print(f"  Can reach end: 100% ({len(nodes)} nodes, 0 dead-ends)")

# 4. Check BPMNDI Diagram Elements
plane = root.find('.//bpmndi:BPMNPlane', ns)
assert plane is not None, "BPMNPlane missing"
shapes = plane.findall('bpmndi:BPMNShape', ns)
edges = plane.findall('bpmndi:BPMNEdge', ns)
print(f"\nBPMNDI Shapes: {len(shapes)}")
print(f"BPMNDI Edges: {len(edges)}")

# Check that every node and flow has a diagram representation
missing_shapes = set(all_flow_nodes.keys()) - {s.attrib['bpmnElement'] for s in shapes}
print(f"Missing Shapes: {len(missing_shapes)}")
assert len(missing_shapes) == 0, f"Nodes without shape: {missing_shapes}"

all_flow_ids = set()
for pid, flows in proc_flows.items():
    for eid, _, _, _ in flows:
        all_flow_ids.add(eid)
for mf in message_flows:
    all_flow_ids.add(mf.attrib['id'])

missing_edges = all_flow_ids - {e.attrib['bpmnElement'] for e in edges}
print(f"Missing Edges: {len(missing_edges)}")
assert len(missing_edges) == 0, f"Flows without edge: {missing_edges}"

print("\n==========================================")
print("AUDIT BEF4LLM: ALL GATES 100% PASSED!")
print("==========================================")
