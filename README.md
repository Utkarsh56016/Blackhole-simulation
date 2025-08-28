# 3D Black Hole Particle Disk Simulation

A visually stunning 3D simulation of particles orbiting a black hole using the Paczyński–Wiita pseudo-Newtonian potential. This implementation uses NumPy for calculations and Matplotlib for real-time 3D visualization.

![Black Hole Simulation](Figure_1.png)

## Features
- **Physics**: Implements the Paczyński–Wiita potential to simulate strong gravitational effects near a black hole.
- **Visualization**: Renders a real-time 3D animation with a rotating camera.
- **Performance**: Efficiently written using NumPy for vectorized calculations.
- **Customization**: Key simulation parameters can be easily modified in the script.

## Requirements
- Python 3.9+
- NumPy
- Matplotlib

All dependencies are listed in `requirements.txt`.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Utkarsh56016/blackhole-simulation.git
    cd blackhole-simulation
    ```

2.  (Recommended) Create and activate a virtual environment:
    ```bash
    # On macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate

    # On Windows
    py -3 -m venv .venv
    .venv\Scripts\activate
    ```

3.  Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the simulation, execute the following command in your terminal:

```bash
python blackhole_sim_3d.py
```

A Matplotlib window will open, displaying the 3D animation. Close the window to stop the simulation.

## Customization

You can adjust the following parameters at the top of the `blackhole_sim_3d.py` file:

-   `N`: Number of particles.
-   `r_inner`, `r_outer`: Inner and outer radii of the accretion disk.
-   `dt`: Time step for the integration.
-   `steps_per_frame`: Number of simulation steps to run per animation frame.
-   `thickness_sigma`: Vertical thickness of the disk.
-   `plane_tilt_deg`: Tilt of the disk plane for a better viewing angle.
-   `rotate_camera`: Set to `True` or `False` to enable or disable camera rotation.

## Author

**Utkarsh Mishra**
- GitHub: [Utkarsh56016](https://github.com/Utkarsh56016)
- Email: utkarshmishrahe0450@gmail.com

## License

This project is licensed under the MIT License.
