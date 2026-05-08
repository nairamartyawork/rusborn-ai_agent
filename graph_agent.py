import matplotlib.pyplot as plt

def generate_graph():
    # Dummy research data
    models = ["Model A", "Model B", "Model C"]
    accuracy = [75, 85, 90]

    plt.figure()
    plt.bar(models, accuracy)
    plt.xlabel("Models")
    plt.ylabel("Accuracy (%)")
    plt.title("Model Comparison")

    plt.savefig("output/graph.png")
    plt.close()

    return "output/graph.png"