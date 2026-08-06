import matplotlib.pyplot as plt

'''
Base class for plotting data using matplotlib. Provides a simple structure to create plots fit for a scientific report.
'''
class BasePlot:
    def __init__(self, figsize = (16, 12), font_big = 28, font_medium = 24, font_small = 20):

        self.fig, self.ax = plt.subplots(figsize=figsize)

        self.font_big = font_big
        self.font_medium = font_medium
        self.font_small = font_small

        self.ax.tick_params(axis='both', which='major', labelsize=self.font_medium)
        self.ax.tick_params(axis='both', which='minor', labelsize=self.font_small)

        self.xdata = []
        self.ydata = []

        self.num_datasets = 0 

        self.legends = []
        self.colours = []
        self.markers = []
        self.linestyles = []
        
    def add_dataset(self, x, y, label = None, colour = None, marker = None, linestyle = None):

        if len(x) != len(y):
            raise ValueError("x and y must have the same length")

        x_loc = x
        y_loc = y

        if len(x) == 1:
            x_loc = [x]
            y_loc = [y] 

        self.xdata.append(x_loc)
        self.ydata.append(y_loc)
        self.legends.append(label)
        self.colours.append(colour)
        self.markers.append(marker)
        self.linestyles.append(linestyle)
        self.num_datasets += 1

    def xlabel(self, label):
        self.ax.set_xlabel(label, fontsize=self.font_big)
    def ylabel(self, label):
        self.ax.set_ylabel(label, fontsize=self.font_big)

    def draw(self):
        for dataset in range(self.num_datasets):
            lineplot = self.ax.plot(self.xdata[dataset], self.ydata[dataset], 
                                    label = self.legends[dataset], 
                                    color = self.colours[dataset],
                                    marker = self.markers[dataset],
                                    linestyle = self.linestyles[dataset])

    def legend(self, loc='best', bbox_x=None, bbox_y=None):
        kwargs = {}
        kwargs['loc'] = loc
        kwargs['fontsize'] = self.font_small
        if bbox_x is not None and bbox_y is not None:
            kwargs['bbox_to_anchor'] = (bbox_x, bbox_y)

        self.ax.legend(**kwargs)

    def title(self, title, y = 1.05):
        self.ax.set_title(title, fontsize=self.font_big, y=y)

    def show(self):
        plt.show()

    def save(self, filename = "plot.png", dpi=300):
        self.fig.savefig(filename, bbox_inches='tight', dpi=dpi)


def plot_example():
    plot = BasePlot()
    plot.add_dataset([1, 2, 3], [4, 5, 6], label='Dataset 1', linestyle = "--")
    plot.add_dataset([1, 2, 3], [6, 5, 4], label='Dataset 2')
    plot.xlabel('X Label')
    plot.ylabel('Y Label')
    plot.draw()
    plot.legend(loc='upper left')
    plot.show()

    return 0

if __name__ == "__main__":
    plot_example()
