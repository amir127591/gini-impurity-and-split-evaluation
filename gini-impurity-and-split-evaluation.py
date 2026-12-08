def gini_impurity(class_counts):
    """Calculate Gini impurity from class counts."""
    total = sum(class_counts.values())
    if total == 0:
        raise ValueError("Gini impurity is undefined for an empty group.")

    probabilities = [count / total for count in class_counts.values()]
    return 1 - sum(probability ** 2 for probability in probabilities)


# Store the number of red and blue balls in each bag.
bags = {
    "Bag 1": {"Red": 10, "Blue": 0},
    "Bag 2": {"Red": 5, "Blue": 5},
    "Bag 3": {"Red": 1, "Blue": 9},
}

# Calculate and display the Gini impurity of each bag.
for bag_name, ball_counts in bags.items():
    print(f"{bag_name}: {gini_impurity(ball_counts):.3f}")
# Define the animal records provided in the exercise.
animals = [
    {"name": "Persian", "weight": 4.5, "ear": 5, "label": "Cat"},
    {"name": "Siamese", "weight": 3, "ear": 7, "label": "Cat"},
    {"name": "Garfield", "weight": 6, "ear": 4, "label": "Cat"},
    {"name": "Shartro", "weight": 5, "ear": 6, "label": "Cat"},
    {"name": "Poodle", "weight": 4, "ear": 11, "label": "Dog"},
    {"name": "Papillon", "weight": 4.5, "ear": 10, "label": "Dog"},
    {"name": "Yorkshire", "weight": 3.5, "ear": 9.5, "label": "Dog"},
]


def weighted_gini_split(data, feature, threshold, target="label"):
    """Calculate weighted Gini impurity for a numeric threshold split."""
    left_group = [row for row in data if row[feature] < threshold]
    right_group = [row for row in data if row[feature] >= threshold]

    if not left_group or not right_group:
        raise ValueError("The threshold must create two non-empty groups.")

    def group_gini(group):
        class_counts = {}
        for row in group:
            label = row[target]
            class_counts[label] = class_counts.get(label, 0) + 1
        return gini_impurity(class_counts)

    total = len(data)
    return (
        len(left_group) / total * group_gini(left_group)
        + len(right_group) / total * group_gini(right_group)
    )


# Evaluate the three candidate splits specified in the exercise.
candidate_splits = [
    ("ear", 4.25),
    ("ear", 7),
    ("weight", 3.75),
]

split_results = {}
for feature, threshold in candidate_splits:
    score = weighted_gini_split(animals, feature, threshold)
    split_name = f"{feature.title()} < {threshold:g}"
    split_results[split_name] = score
    print(f"{split_name}: {score:.3f}")

best_split = min(split_results, key=split_results.get)
print(f"\nBest split: {best_split} (weighted Gini = {split_results[best_split]:.3f})")
# Define the animal records provided in the exercise.
animals = [
    {"name": "Persian", "weight": 4.5, "ear": 5, "label": "Cat"},
    {"name": "Siamese", "weight": 3, "ear": 7, "label": "Cat"},
    {"name": "Garfield", "weight": 6, "ear": 4, "label": "Cat"},
    {"name": "Shartro", "weight": 5, "ear": 6, "label": "Cat"},
    {"name": "Poodle", "weight": 4, "ear": 11, "label": "Dog"},
    {"name": "Papillon", "weight": 4.5, "ear": 10, "label": "Dog"},
    {"name": "Yorkshire", "weight": 3.5, "ear": 9.5, "label": "Dog"},
]


def weighted_gini_split(data, feature, threshold, target="label"):
    """Calculate weighted Gini impurity for a numeric threshold split."""
    left_group = [row for row in data if row[feature] < threshold]
    right_group = [row for row in data if row[feature] >= threshold]

    if not left_group or not right_group:
        raise ValueError("The threshold must create two non-empty groups.")

    def group_gini(group):
        class_counts = {}
        for row in group:
            label = row[target]
            class_counts[label] = class_counts.get(label, 0) + 1
        return gini_impurity(class_counts)

    total = len(data)
    return (
        len(left_group) / total * group_gini(left_group)
        + len(right_group) / total * group_gini(right_group)
    )


# Evaluate the three candidate splits specified in the exercise.
candidate_splits = [
    ("ear", 4.25),
    ("ear", 7),
    ("weight", 3.75),
]

split_results = {}
for feature, threshold in candidate_splits:
    score = weighted_gini_split(animals, feature, threshold)
    split_name = f"{feature.title()} < {threshold:g}"
    split_results[split_name] = score
    print(f"{split_name}: {score:.3f}")

best_split = min(split_results, key=split_results.get)
print(f"\nBest split: {best_split} (weighted Gini = {split_results[best_split]:.3f})")