from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination


model = DiscreteBayesianNetwork([
    ("Rain", "Traffic"),
    ("Traffic", "Late")
])

cpd_rain = TabularCPD(
    variable="Rain",
    variable_card=2,
    values=[[0.7], [0.3]],
    state_names={"Rain": ["No", "Yes"]}
)

cpd_traffic = TabularCPD(
    variable="Traffic",
    variable_card=2,
    values=[
        [0.8, 0.3],
        [0.2, 0.7]
    ],
    evidence=["Rain"],
    evidence_card=[2],
    state_names={
        "Traffic": ["No", "Yes"],
        "Rain": ["No", "Yes"]
    }
)

cpd_late = TabularCPD(
    variable="Late",
    variable_card=2,
    values=[
        [0.9, 0.2],
        [0.1, 0.8]
    ],
    evidence=["Traffic"],
    evidence_card=[2],
    state_names={
        "Late": ["No", "Yes"],
        "Traffic": ["No", "Yes"]
    }
)

model.add_cpds(cpd_rain, cpd_traffic, cpd_late)

print("Model valid:", model.check_model())

inference = VariableElimination(model)

result = inference.query(
    variables=["Late"],
    evidence={"Rain": "Yes"}
)

print("\nProbability of being late given that it is raining:")
print(result)