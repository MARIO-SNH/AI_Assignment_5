from rdflib import Graph, URIRef, Literal, Namespace

EX = Namespace("http://example.org/travel/")

graph = Graph()

graph.add((EX.Paris, EX.hasAttraction, EX.EiffelTower))
graph.add((EX.Paris, EX.hasAttraction, EX.LouvreMuseum))
graph.add((EX.Paris, EX.hasFood, Literal("Croissant")))
graph.add((EX.Napa, EX.hasAttraction, EX.WineTrain))
graph.add((EX.Napa, EX.hasFood, Literal("Wine and Cheese")))
graph.add((EX.Tokyo, EX.hasAttraction, EX.GhibliMuseum))
graph.add((EX.Tokyo, EX.hasFood, Literal("Ramen")))

query = """
SELECT ?attraction
WHERE {
    <http://example.org/travel/Paris> <http://example.org/travel/hasAttraction> ?attraction .
}
"""

print("Attractions in Paris:")
for row in graph.query(query):
    print(row.attraction)

graph.serialize(destination="travel_knowledge_graph.ttl", format="turtle")
print("\nKnowledge graph saved as travel_knowledge_graph.ttl")