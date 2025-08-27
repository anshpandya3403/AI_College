import numpy as np

P_A = 0.8
P_C = 0.5

P_G_given_A_C = {
    (True, True): 0.9,
    (True, False): 0.7,
    (False, True): 0.6,
    (False, False): 0.3,
}

P_J_given_G = {
    "Good": 0.8,
    "OK": 0.2,
}

P_S_given_G = {
    "Good": 0.7,
    "OK": 0.3,
}

def monte_carlo_simulation(target_node, evidence, num_samples):
    count_target = 0
    count_evidence = 0

    for _ in range(num_samples):
        A = np.random.rand() < P_A
        C = np.random.rand() < P_C
        G_prob = P_G_given_A_C[(A, C)]
        G = "Good" if np.random.rand() < G_prob else "OK"
        J_prob = P_J_given_G[G]
        J = "yes" if np.random.rand() < J_prob else "no"
        S_prob = P_S_given_G[G]
        S = "yes" if np.random.rand() < S_prob else "no"

        variable_mapping = {"A": A, "C": C, "G": G, "J": J, "S": S}

        # Remove 'G' from evidence to avoid trivial matching
        evidence_matches = all(variable_mapping[node] == value for node, value in evidence.items() if node != 'G')

        if evidence_matches:
            count_evidence += 1
            if variable_mapping[target_node] == "Good":
                count_target += 1

    return count_target / count_evidence if count_evidence > 0 else 0

target_node = "J"
evidence = {"A": True, "C": True}  
num_samples = 1000
probability = monte_carlo_simulation(target_node, evidence, num_samples)

print(f"Estimated P({target_node} = 'Good' | A='yes', C='yes') = {probability:.4f}")