from knowledge_base import knowledge_base


def forward_chaining(initial_facts):

    facts = set(initial_facts)

    fired_rules = []
    conclusions = []

    new_fact_found = True

    while new_fact_found:

        new_fact_found = False

        for rule in knowledge_base:

            conditions = set(rule["conditions"])

            if conditions.issubset(facts):

                conclusion = rule["conclusion"]

                if conclusion not in facts:

                    facts.add(conclusion)

                    conclusions.append(conclusion)

                    fired_rules.append(rule["rule"])

                    new_fact_found = True

    return conclusions, fired_rules