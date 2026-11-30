import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def graph_two_dimensional(data, means, stds, target="rained", w=None):
    # Get the two feature names automatically
    features = [col for col in means.index]

    if len(features) != 2:
        raise ValueError("Graph requires exactly 2 features")

    x_name, y_name = features

    # Colours for classified data
    color_map = {1: "blue", 0: "red"}
    colors = data[target].map(color_map).fillna("gray")

    fig, ax = plt.subplots()

    # Plot original data
    ax.scatter(
        data[x_name],
        data[y_name],
        c=colors,
        alpha=0.8
    )

    # Generate X values for the decision boundary
    x_values = np.linspace(
        data[x_name].min(),
        data[x_name].max(),
        100
    )

    # Convert X values to scaled values
    x_scaled = (x_values - means[x_name]) / stds[x_name]

    # Decision boundary:
    # 0 = w0 + w1*x_scaled + w2*y_scaled

    if w is not None:
        if abs(w[2]) > 1e-12:
            y_scaled = -(w[0] + w[1] * x_scaled) / w[2]

            # Convert back to original units
            y_values = y_scaled * stds[y_name] + means[y_name]

            ax.plot(
                x_values,
                y_values,
                color="green",
                linestyle="--",
                label="Decision Boundary"
            )

        elif abs(w[1]) > 1e-12:
            # Handle vertical decision boundary
            x_boundary = (
                -w[0] / w[1]
            ) * stds[x_name] + means[x_name]

            ax.axvline(
                x_boundary,
                color="green",
                linestyle="--",
                label="Decision Boundary"
            )

    ax.set_xlabel(x_name)
    ax.set_ylabel(y_name)
    ax.set_title("Perceptron Classification")


    ax.legend()
    plt.show()