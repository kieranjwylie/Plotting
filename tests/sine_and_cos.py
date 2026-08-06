from plotting.plotclass import BasePlot

if __name__ == "__main__":
    import numpy as np
    import matplotlib.pyplot as plt

    x = np.linspace(0, 2 * np.pi, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)

    plot = BasePlot()
    plot.add_dataset(x, y1, label='Sine', colour='blue', marker='o', linestyle='-')
    plot.add_dataset(x, y2, label='Cosine', colour='red', marker='x', linestyle='--')
    plot.xlabel('Angle [radians]')
    plot.ylabel('Function value')
    plot.title('Sine and Cosine Functions')
    plot.ax.legend()
    plot.draw()
    plt.show()