import matplotlib.pyplot as plt

# One look for every figure in the report
plt.rcParams["figure.figsize"] = (7, 4.5)
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["savefig.bbox"] = "tight"
plt.rcParams["font.size"] = 11
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.labelsize"] = 11
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.3

# Dementia stage: light to dark as severity rises
GROUP_ORDER = ["Nondemented", "Very mild", "Mild/Moderate"]
GROUP_COLORS = {
    "Nondemented":   "#A8C4DC",
    "Very mild":     "#5B8FB9",
    "Mild/Moderate": "#2E5E86",
}
SEX_COLORS = {"F": "#C77B8B", "M": "#6B8E9F"}
