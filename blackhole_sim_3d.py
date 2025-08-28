import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401  (needed for 3D projection)

"""
3D Black Hole Particle Disk Simulation (Matplotlib 3D)

- Potential: Paczyński–Wiita pseudo-Newtonian
  Phi(r) = -GM / (r - r_s), with r_s = 2GM/c^2 (set G M = 1, c = 1 => r_s = 2)
- Acceleration: a = - GM/(r - r_s)^2 * r_hat (applied in 3D)
- Integrator: Leapfrog (kick-drift-kick)
- Units: GM = 1, c = 1

This renders a 3D particle disk with slight thickness and tilt around a central
black hole. Camera azimuth slowly rotates for a dynamic view.
"""


# Simulation parameters

GM = 1.0
rs = 2.0
soften = 0.03

N = 5000                 # Number of particles (increased for denser look)
r_inner = 3.2
r_outer = 14.0

# Integration
dt = 0.008
steps_per_frame = 2

# Disk geometry
thickness_sigma = 0.08   # Std dev of z height ~ fraction of radius
plane_tilt_deg = 20.0    # Tilt disk for nicer perspective

# Camera
rotate_camera = True
azimuth_rate = 0.5       # degrees per frame

random_seed = 7
np.random.seed(random_seed)


# Initialization

# Random radii and angles in disk
# Bias radii toward the inner region for visual density using log-uniform sampling:
# p(r) ∝ 1/r  => r = r_inner * (r_outer/r_inner)^u
u = np.random.random(N)
r = r_inner * (r_outer / r_inner) ** u
phi = np.random.uniform(0, 2*np.pi, N)

# Base (untilted) positions in xy-plane
x0 = r * np.cos(phi)
y0 = r * np.sin(phi)
# Add thickness: z ~ N(0, sigma * r)
z0 = np.random.normal(loc=0.0, scale=thickness_sigma * r, size=N)

# Tilt the disk around the x-axis by plane_tilt_deg
alpha = np.deg2rad(plane_tilt_deg)
ca, sa = np.cos(alpha), np.sin(alpha)

x = x0
y = ca * y0 - sa * z0
z = sa * y0 + ca * z0

# Circular speed in PW potential: v = sqrt(GM * r) / (r - rs)
vcirc = np.sqrt(GM * r) / np.maximum(r - rs, soften)
# Tangential direction in the local (untilted) disk plane is perpendicular to (x0, y0, 0)
# Unit tangent in xy: (-sin phi, cos phi, 0), then rotate tilt for 3D velocity
vx0 = -vcirc * np.sin(phi)
vy0 =  vcirc * np.cos(phi)
vz0 =  0.0 * vcirc

# Apply same tilt rotation to velocity vector
vx = vx0
vy = ca * vy0 - sa * vz0
vz = sa * vy0 + ca * vz0

# Small random velocity perturbations to create structure
perturb_scale = 0.03
vx += perturb_scale * vcirc * np.random.normal(size=N)
vy += perturb_scale * vcirc * np.random.normal(size=N)
vz += perturb_scale * vcirc * np.random.normal(size=N)


# Dynamics


def accel(x, y, z):
    r = np.sqrt(x*x + y*y + z*z) + 1e-12
    denom = np.maximum(r - rs, soften)
    a_mag = -GM / (denom * denom)
    ax = a_mag * (x / r)
    ay = a_mag * (y / r)
    az = a_mag * (z / r)
    return ax, ay, az


def leapfrog_step(x, y, z, vx, vy, vz, dt):
    ax, ay, az = accel(x, y, z)
    vxh = vx + 0.5 * dt * ax
    vyh = vy + 0.5 * dt * ay
    vzh = vz + 0.5 * dt * az

    xn = x + dt * vxh
    yn = y + dt * vyh
    zn = z + dt * vzh

    axn, ayn, azn = accel(xn, yn, zn)
    vxn = vxh + 0.5 * dt * axn
    vyn = vyh + 0.5 * dt * ayn
    vzn = vzh + 0.5 * dt * azn
    return xn, yn, zn, vxn, vyn, vzn


# Visualization

plt.style.use('dark_background')
fig = plt.figure(figsize=(8.5, 7.5))
ax3 = fig.add_subplot(111, projection='3d')
ax3.set_facecolor('black')

# Axis limits
R = r_outer * 1.25
ax3.set_xlim(-R, R)
ax3.set_ylim(-R, R)
ax3.set_zlim(-R*0.6, R*0.6)
ax3.set_box_aspect((1, 1, 0.7))
ax3.set_title('3D Black Hole Disk (Paczynski–Wiita) — Leapfrog', pad=12)
ax3.set_xlabel('x [GM/c^2]')
ax3.set_ylabel('y [GM/c^2]')
ax3.set_zlabel('z [GM/c^2]')

# Draw a simple black hole sphere at radius rs (visual only)
# Use a small sphere surface with very low resolution for speed
u = np.linspace(0, 2*np.pi, 24)
v = np.linspace(0, np.pi, 12)
xs = rs * np.outer(np.cos(u), np.sin(v))
ys = rs * np.outer(np.sin(u), np.sin(v))
zs = rs * np.outer(np.ones_like(u), np.cos(v))
ax3.plot_surface(xs, ys, zs, color='black', edgecolor='none', zorder=10)

# Particle colors based on initial radius
colors = plt.cm.plasma((r - r_inner) / (r_outer - r_inner + 1e-9))
scat = ax3.scatter(x, y, z, s=2, c=colors, alpha=0.85, linewidths=0)

_time = 0.0

# Annotation
text = ax3.text2D(0.02, 0.98, '', transform=ax3.transAxes, va='top', ha='left', fontsize=9, color='white')


def init_anim():
    # For 3D scatter, update via private API _offsets3d
    scat._offsets3d = (x, y, z)
    text.set_text('t = 0.00')
    return scat, text


def update_anim(frame):
    global x, y, z, vx, vy, vz, _time

    for _ in range(steps_per_frame):
        x, y, z, vx, vy, vz = leapfrog_step(x, y, z, vx, vy, vz, dt)
        _time += dt

    scat._offsets3d = (x, y, z)

    if rotate_camera:
        az = ax3.azim + azimuth_rate
        ax3.view_init(elev=ax3.elev, azim=az)

    text.set_text(f't = {_time:.2f}')
    return scat, text


anim = FuncAnimation(fig, update_anim, init_func=init_anim, interval=20, blit=False)

if __name__ == '__main__':
    plt.show()
