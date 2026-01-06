from math import sqrt


def assign(clusters, points):
    if len(clusters) == 0:
        return []

    # Clear points in each cluster
    for cluster in clusters:
        cluster["points"] = []

    # Add each point to it's nearest cluster
    for point in points:
        min_dist = 999999
        nearest_cluster_index = (
            None  # Won't end up as none since we know there is at least one cluster
        )

        # Find nearest cluster
        for index, cluster in enumerate(clusters):
            dist = sqrt(
                ((point[0] - cluster["centroid"][0]) ** 2)
                + ((point[1] - cluster["centroid"][1]) ** 2)
            )
            if dist < min_dist:
                min_dist = dist
                nearest_cluster_index = index

        clusters[nearest_cluster_index]["points"].append(point)

    return clusters


def update(clusters):
    for cluster in clusters:
        # Don't do anything if cluster has no points (to avoid division by zero)
        if len(cluster["points"]) == 0:
            continue

        print("cluster: ", cluster)
        cluster["centroid"] = (
            sum([point[0] for point in cluster["points"]]) // len(cluster["points"]),
            sum([point[1] for point in cluster["points"]]) // len(cluster["points"]),
        )

    return clusters
