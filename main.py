import pygame
from time import sleep
from math import sqrt

import frontend_classes as fc
import k_means_functions

# Setup
pygame.init()
SCREEN_SIZE = (800, 600)
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Clustering Experiments")
clock = pygame.time.Clock()

# Constants
FPS = 20
CLUSTER_COLORS = ["Red", "Blue", "Green", "Purple", "Orange", "Brown", "Gray", "Yellow"]

# Initialising variables
points = []
clusters = []

# Initialise interface
mode = "none"  # Can be: none, addPoints, addClusters, remove
isInAssignment = False  # Current K-Means state
menu_height = 50

BUTTON_WIDTH = 150
add_points_button = fc.Button(10, 10, BUTTON_WIDTH, 30, "Add points")
add_clusters_button = fc.Button(BUTTON_WIDTH + 20, 10, BUTTON_WIDTH, 30, "Add clusters")
remove_button = fc.Button(BUTTON_WIDTH * 2 + 40, 10, BUTTON_WIDTH, 30, "Remove")
clear_button = fc.Button(BUTTON_WIDTH * 3 + 60, 10, BUTTON_WIDTH, 30, "Clear")

progress_button = fc.Button(
    10,
    50,
    BUTTON_WIDTH,
    30,
    "Assign",
)


def toggle_mode(current_mode, button_mode):
    if current_mode == button_mode:
        return "none"
    return button_mode


# Main loop
running = True
while running:
    sleep(1 / FPS)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break

        # Handle mode buttons
        if add_points_button.is_clicked(event):
            mode = toggle_mode(mode, "addPoints")
        elif add_clusters_button.is_clicked(event):
            mode = toggle_mode(mode, "addClusters")
        elif remove_button.is_clicked(event):
            mode = toggle_mode(mode, "remove")

        elif clear_button.is_clicked(event):
            points = []
            clusters = []

        elif progress_button.is_clicked(event):
            if isInAssignment:  # Meaning button press should read update (so update)
                clusters = k_means_functions.update(clusters)
            else:
                clusters = k_means_functions.assign(clusters, points)

            # Toggle mode
            isInAssignment = not isInAssignment

            # Update text
            progress_button.text = "Update" if isInAssignment else "Assign"

        elif event.type == pygame.MOUSEBUTTONUP:
            pos = pygame.mouse.get_pos()
            if pos[1] > 90:
                if mode == "addPoints":
                    points.append(pos)
                    print(f"New Point: {pos}")

                if mode == "addClusters":
                    clusters.append(
                        {
                            "id": len(clusters),
                            "centroid": pos,
                            "color": CLUSTER_COLORS[
                                len(clusters) % len(CLUSTER_COLORS)
                            ],
                            "points": [],
                        }
                    )
                    print(f"New Cluster: {pos}")

                if mode == "remove":
                    point_distances = [
                        sqrt(((point[0] - pos[0]) ** 2) + ((point[1] - pos[1]) ** 2))
                        for point in points
                    ] + [999999]

                    cluster_distances = [
                        sqrt(
                            ((cluster["centroid"][0] - pos[0]) ** 2)
                            + ((cluster["centroid"][1] - pos[1]) ** 2)
                        )
                        for cluster in clusters
                    ] + [999999]

                    if min(cluster_distances + point_distances) < 5:
                        if min(point_distances) < min(cluster_distances):
                            points.pop(point_distances.index(min(point_distances)))
                        else:
                            clusters.pop(
                                cluster_distances.index(min(cluster_distances))
                            )

    # Clear screen
    screen.fill((255, 255, 255))  # White background
    pygame.draw.line(screen, (0, 0, 0), (0, 90), (SCREEN_SIZE[0], 90))

    # Render
    add_points_button.draw(screen)
    add_clusters_button.draw(screen)
    remove_button.draw(screen)
    clear_button.draw(screen)
    progress_button.draw(screen)

    for cluster in clusters:
        pygame.draw.circle(screen, cluster["color"], cluster["centroid"], 5, width=2)
        for point in cluster["points"]:
            pygame.draw.circle(screen, cluster["color"], point, 5)

    # Only seperately draw points that are not in a cluster
    clustered_points = {point for cluster in clusters for point in cluster["points"]}
    for point in points:
        if point not in clustered_points:
            pygame.draw.circle(screen, (0, 0, 0), point, 5)

    # Update
    pygame.display.flip()

pygame.quit()
