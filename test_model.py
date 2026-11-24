from forward_chaining import forward_chaining

facts = [
    "power_high",
    "voltage_abnormal",
    "smoke_detected"
]
    

conclusions, rules = forward_chaining(facts)

print("Initial Facts:", facts)

print("Rules Fired:", rules)

print("Final Conclusions:", conclusions)