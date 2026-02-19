# start by running this command pip install numpy trimesh
import numpy as np
import trimesh

# Define the parameters for the renal arterial vessel
n_vessels = 100
n_points = 100
diameter = 0.5

# Generate random positions and directions for the vessels
positions = np.random.rand(n_vessels, 3)
directions = np.random.randn(n_vessels, 3)
directions /= np.linalg.norm(directions, axis=1)[:, None]

# Generate the vessel mesh using the trimesh library
vertices = []
faces = []
for i in range(n_vessels):
    # Generate points along the vessel
    t = np.linspace(0, 1, n_points)
    points = positions[i] + t[:, None] * diameter * directions[i][None, :]
    
    # Create a cylinder for the vessel segment
    cylinder = trimesh.creation.cylinder(radius=diameter/2, height=np.linalg.norm(points[1:] - points[:-1], axis=1))
    
    # Translate the cylinder to the correct position
    cylinder.vertices += points[None, :, :] - cylinder.vertices[:, None, :]
    
    # Add the cylinder to the mesh
    vertices += cylinder.vertices.tolist()
    faces += cylinder.faces.tolist()

# Create a trimesh object from the vertices and faces
vessel_mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

# Save the mesh to a file
vessel_mesh.export("vessel.obj")