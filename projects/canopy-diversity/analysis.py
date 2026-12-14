import statistics
# Synthetic (openness %, richness) pairs
samples = [(15,3),(25,4),(35,5),(45,4),(55,7),(65,8),(75,7)]
x,y = zip(*samples)
print("Pearson correlation:", round(statistics.correlation(x,y),3))
print("Mean richness:", round(statistics.mean(y),2))
assert statistics.correlation([1,2,3],[2,4,6]) > .999
