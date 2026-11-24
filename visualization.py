import networkx as nx
import matplotlib.pyplot as plt

from knowledge_base import knowledge_base


def draw_rule_graph(facts, fired_rules):

    G = nx.DiGraph()

    for rule in knowledge_base:

        if rule["rule"] in fired_rules:

            rule_name = rule["rule"]
            conclusion = rule["conclusion"]

            G.add_node(rule_name)

            for condition in rule["conditions"]:

                if condition in facts:

                    G.add_edge(condition, rule_name)

            G.add_edge(rule_name, conclusion)

    if len(G.nodes) == 0:
        return None

    fig, ax = plt.subplots(figsize=(11, 6))

    pos = nx.spring_layout(G, seed=42)

    labels = {
        node: str(node).replace("_", " ").title()
        for node in G.nodes
    }

    nx.draw_networkx(
        G,
        pos,
        labels=labels,
        with_labels=True,
        node_size=2800,
        font_size=9,
        arrows=True,
        ax=ax
    )

    ax.set_title("Forward Chaining Rule Execution")
    ax.axis("off")

    plt.tight_layout()

    return fig