import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from mpl_toolkits.mplot3d import Axes3D
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import os

# ============================================================
# 1. Setup & Fuzzy Definitions
# ============================================================

# --- Variable Definitions ---
x_speed = ctrl.Antecedent(np.linspace(-1, 1, 201), 'x_speed')
x_speed['NLSX'] = fuzz.trapmf(x_speed.universe, [-1, -1, -0.5, -0.1]) 
x_speed['NSSX'] = fuzz.trimf(x_speed.universe, [-0.6, -0.3, 0])        
x_speed['ZSX']  = fuzz.trimf(x_speed.universe, [-0.1, 0, 0.1])         
x_speed['PSSX'] = fuzz.trimf(x_speed.universe, [0, 0.3, 0.6])          
x_speed['PLSX'] = fuzz.trapmf(x_speed.universe, [0.1, 0.5, 1, 1])      

y_speed = ctrl.Antecedent(np.linspace(-1, 1, 201), 'y_speed')
y_speed['NLSY'] = fuzz.trapmf(y_speed.universe, [-1, -1, -0.5, -0.1])
y_speed['NSSY'] = fuzz.trimf(y_speed.universe, [-0.6, -0.3, 0])
y_speed['ZSY']  = fuzz.trimf(y_speed.universe, [-0.1, 0, 0.1])
y_speed['PSSY'] = fuzz.trimf(y_speed.universe, [0, 0.3, 0.6])
y_speed['PLSY'] = fuzz.trapmf(y_speed.universe, [0.1, 0.5, 1, 1])

x_pos = ctrl.Antecedent(np.linspace(-0.1, 0.1, 501), 'x_pos')
x_pos['NLDX'] = fuzz.trapmf(x_pos.universe, [-0.1, -0.1, -0.05, -0.01])
x_pos['NSDX'] = fuzz.trimf(x_pos.universe, [-0.06, -0.03, 0])
x_pos['ZDX']  = fuzz.trimf(x_pos.universe, [-0.01, 0, 0.01])
x_pos['PSDX'] = fuzz.trimf(x_pos.universe, [0, 0.03, 0.06])
x_pos['PLDX'] = fuzz.trapmf(x_pos.universe, [0.01, 0.05, 0.1, 0.1])

y_pos = ctrl.Antecedent(np.linspace(-0.1, 0.1, 501), 'y_pos')
y_pos['NLDY'] = fuzz.trapmf(y_pos.universe, [-0.1, -0.1, -0.05, -0.01])
y_pos['NSDY'] = fuzz.trimf(y_pos.universe, [-0.06, -0.03, 0])
y_pos['ZDY']  = fuzz.trimf(y_pos.universe, [-0.01, 0, 0.01])
y_pos['PSDY'] = fuzz.trimf(y_pos.universe, [0, 0.03, 0.06])
y_pos['PLDY'] = fuzz.trapmf(y_pos.universe, [0.01, 0.05, 0.1, 0.1])

# Force ("Balanced" Tuning)
x_force = ctrl.Consequent(np.linspace(-0.025, 0.025, 501), 'x_force')
x_force['NLX'] = fuzz.trapmf(x_force.universe, [-0.025, -0.025, -0.018, -0.008])
x_force['NSX'] = fuzz.trimf(x_force.universe, [-0.018, -0.009, 0])
x_force['ZX']  = fuzz.trimf(x_force.universe, [-0.005, 0, 0.005])
x_force['PSX'] = fuzz.trimf(x_force.universe, [0, 0.009, 0.018])
x_force['PLX'] = fuzz.trapmf(x_force.universe, [0.008, 0.018, 0.025, 0.025])

y_force = ctrl.Consequent(np.linspace(-0.025, 0.025, 501), 'y_force')
y_force['NLY'] = fuzz.trapmf(y_force.universe, [-0.025, -0.025, -0.018, -0.008])
y_force['NSY'] = fuzz.trimf(y_force.universe, [-0.018, -0.009, 0])
y_force['ZY']  = fuzz.trimf(y_force.universe, [-0.005, 0, 0.005])
y_force['PSY'] = fuzz.trimf(y_force.universe, [0, 0.009, 0.018])
y_force['PLY'] = fuzz.trapmf(y_force.universe, [0.008, 0.018, 0.025, 0.025])

# --- Rules ---
rules_x = [
    ctrl.Rule(x_pos['NLDX'] & x_speed['NLSX'], x_force['PLX']),
    ctrl.Rule(x_pos['NLDX'] & x_speed['NSSX'], x_force['PLX']),
    ctrl.Rule(x_pos['NLDX'] & x_speed['ZSX'],  x_force['PLX']),
    ctrl.Rule(x_pos['NLDX'] & x_speed['PSSX'], x_force['PSX']),
    ctrl.Rule(x_pos['NLDX'] & x_speed['PLSX'], x_force['ZX']),
    ctrl.Rule(x_pos['NSDX'] & x_speed['NLSX'], x_force['PLX']),
    ctrl.Rule(x_pos['NSDX'] & x_speed['NSSX'], x_force['PSX']),
    ctrl.Rule(x_pos['NSDX'] & x_speed['ZSX'],  x_force['PSX']),
    ctrl.Rule(x_pos['NSDX'] & x_speed['PSSX'], x_force['ZX']),
    ctrl.Rule(x_pos['NSDX'] & x_speed['PLSX'], x_force['NSX']),
    ctrl.Rule(x_pos['ZDX'] & x_speed['NLSX'], x_force['PLX']),
    ctrl.Rule(x_pos['ZDX'] & x_speed['NSSX'], x_force['PSX']),
    ctrl.Rule(x_pos['ZDX'] & x_speed['ZSX'],  x_force['ZX']),
    ctrl.Rule(x_pos['ZDX'] & x_speed['PSSX'], x_force['NSX']),
    ctrl.Rule(x_pos['ZDX'] & x_speed['PLSX'], x_force['NLX']),
    ctrl.Rule(x_pos['PSDX'] & x_speed['NLSX'], x_force['PSX']),
    ctrl.Rule(x_pos['PSDX'] & x_speed['NSSX'], x_force['ZX']),
    ctrl.Rule(x_pos['PSDX'] & x_speed['ZSX'],  x_force['NSX']),
    ctrl.Rule(x_pos['PSDX'] & x_speed['PSSX'], x_force['NSX']),
    ctrl.Rule(x_pos['PSDX'] & x_speed['PLSX'], x_force['NLX']),
    ctrl.Rule(x_pos['PLDX'] & x_speed['NLSX'], x_force['ZX']),
    ctrl.Rule(x_pos['PLDX'] & x_speed['NSSX'], x_force['NSX']),
    ctrl.Rule(x_pos['PLDX'] & x_speed['ZSX'],  x_force['NLX']),
    ctrl.Rule(x_pos['PLDX'] & x_speed['PSSX'], x_force['NLX']),
    ctrl.Rule(x_pos['PLDX'] & x_speed['PLSX'], x_force['NLX']),
]

rules_y = [
    ctrl.Rule(y_pos['NLDY'] & y_speed['NLSY'], y_force['PLY']),
    ctrl.Rule(y_pos['NLDY'] & y_speed['NSSY'], y_force['PLY']),
    ctrl.Rule(y_pos['NLDY'] & y_speed['ZSY'],  y_force['PLY']),
    ctrl.Rule(y_pos['NLDY'] & y_speed['PSSY'], y_force['PSY']),
    ctrl.Rule(y_pos['NLDY'] & y_speed['PLSY'], y_force['ZY']),
    ctrl.Rule(y_pos['NSDY'] & y_speed['NLSY'], y_force['PLY']),
    ctrl.Rule(y_pos['NSDY'] & y_speed['NSSY'], y_force['PSY']),
    ctrl.Rule(y_pos['NSDY'] & y_speed['ZSY'],  y_force['PSY']),
    ctrl.Rule(y_pos['NSDY'] & y_speed['PSSY'], y_force['ZY']),
    ctrl.Rule(y_pos['NSDY'] & y_speed['PLSY'], y_force['NSY']),
    ctrl.Rule(y_pos['ZDY'] & y_speed['NLSY'], y_force['PLY']),
    ctrl.Rule(y_pos['ZDY'] & y_speed['NSSY'], y_force['PSY']),
    ctrl.Rule(y_pos['ZDY'] & y_speed['ZSY'],  y_force['ZY']),
    ctrl.Rule(y_pos['ZDY'] & y_speed['PSSY'], y_force['NSY']),
    ctrl.Rule(y_pos['ZDY'] & y_speed['PLSY'], y_force['NLY']),
    ctrl.Rule(y_pos['PSDY'] & y_speed['NLSY'], y_force['PSY']),
    ctrl.Rule(y_pos['PSDY'] & y_speed['NSSY'], y_force['ZY']),
    ctrl.Rule(y_pos['PSDY'] & y_speed['ZSY'],  y_force['NSY']),
    ctrl.Rule(y_pos['PSDY'] & y_speed['PSSY'], y_force['NSY']),
    ctrl.Rule(y_pos['PSDY'] & y_speed['PLSY'], y_force['NLY']),
    ctrl.Rule(y_pos['PLDY'] & y_speed['NLSY'], y_force['ZY']),
    ctrl.Rule(y_pos['PLDY'] & y_speed['NSSY'], y_force['NSY']),
    ctrl.Rule(y_pos['PLDY'] & y_speed['ZSY'],  y_force['NLY']),
    ctrl.Rule(y_pos['PLDY'] & y_speed['PSSY'], y_force['NLY']),
    ctrl.Rule(y_pos['PLDY'] & y_speed['PLSY'], y_force['NLY']),
]

ctrl_system_x = ctrl.ControlSystem(rules_x)
ctrl_system_y = ctrl.ControlSystem(rules_y)
sim_x = ctrl.ControlSystemSimulation(ctrl_system_x)
sim_y = ctrl.ControlSystemSimulation(ctrl_system_y)
print("Control Systems created.")



# ============================================================
# 2. Simulation (Mit Servo-Verzögerung UND Luftwiderstand)
# ============================================================
def simulate_ball_physics(n_steps=200, dt=0.01, x0=0.08, y0=0.08):
    m_ball = 0.0027
    g = 9.81
    rolling_factor = 0.6  # Trägheitsmoment einer Hohlkugel
    
    # --- TUNING PARAMETER ---
    
    # 1. Servo-Geschwindigkeit: Wie schnell darf die Platte kippen? (rad/s)
    # Höher = Aggressiver, Niedriger = Träger/Weicher
    MAX_PLATE_SPEED = 3

    # 2. Luftwiderstand/Reibung: Bremswirkung auf den Ball
    # 0.0 = Eisfläche (Vakuum)
    # 0.5 = Leichte Reibung
    # 1.5 = Ping-Pong-Ball (starker Luftwiderstand)
    DRAG_FACTOR = 5

    # Initiale Werte
    curr_x_pos, curr_y_pos = x0, y0
    curr_x_speed, curr_y_speed = 0.0, 0.0
    
    # Initiale Plattenwinkel (Start bei 0)
    plate_theta_x = 0.0
    plate_theta_y = 0.0
    
    history = {'time': [], 'x_pos': [], 'y_pos': [], 'x_force': [], 'y_force': [], 'x_tilt': [], 'y_tilt': []}
    
    print(f"Starting realistic simulation (Drag={DRAG_FACTOR}, ServoSpeed={MAX_PLATE_SPEED})...")
    
    for k in range(n_steps):
        t = k * dt
        
        # ---------------------------------------
        # A. Fuzzy Control (Soll-Wert)
        # ---------------------------------------
        sim_x.input['x_pos'] = curr_x_pos
        sim_x.input['x_speed'] = curr_x_speed
        sim_x.compute()
        target_force_x = sim_x.output['x_force']
        
        sim_y.input['y_pos'] = curr_y_pos
        sim_y.input['y_speed'] = curr_y_speed
        sim_y.compute()
        target_force_y = sim_y.output['y_force']
        
        # ---------------------------------------
        # B. Servo-Motor Simulation (Lag)
        # ---------------------------------------
        # Berechne Soll-Winkel aus der Soll-Kraft
        target_theta_x = np.arcsin(np.clip(target_force_x / (m_ball * g * rolling_factor), -1, 1))
        target_theta_y = np.arcsin(np.clip(target_force_y / (m_ball * g * rolling_factor), -1, 1))
        
        # Begrenze die Änderung pro Zeitschritt (Rate Limiter)
        max_delta = MAX_PLATE_SPEED * dt
        
        # X-Achse Schrittweise annähern
        diff_x = target_theta_x - plate_theta_x
        plate_theta_x += np.clip(diff_x, -max_delta, max_delta)
        
        # Y-Achse Schrittweise annähern
        diff_y = target_theta_y - plate_theta_y
        plate_theta_y += np.clip(diff_y, -max_delta, max_delta)
        
        # ---------------------------------------
        # C. Physik Update (mit DRAG)
        # ---------------------------------------
        
        # 1. Hangabtriebskraft (Gravitation) durch echten Winkel
        gravity_force_x = m_ball * g * np.sin(plate_theta_x)
        gravity_force_y = m_ball * g * np.sin(plate_theta_y)
        
        # 2. Beschleunigung durch Gravitation (inkl. Rollfaktor)
        acc_grav_x = (gravity_force_x / m_ball) * rolling_factor
        acc_grav_y = (gravity_force_y / m_ball) * rolling_factor
        
        # 3. Widerstandskraft (bremst immer gegen die Geschwindigkeit)
        # a_drag = -v * factor
        acc_drag_x = -curr_x_speed * DRAG_FACTOR
        acc_drag_y = -curr_y_speed * DRAG_FACTOR
        
        # Gesamte Beschleunigung
        acc_total_x = acc_grav_x + acc_drag_x
        acc_total_y = acc_grav_y + acc_drag_y
        
        # Integration (Euler)
        curr_x_speed += acc_total_x * dt
        curr_y_speed += acc_total_y * dt
        curr_x_pos += curr_x_speed * dt
        curr_y_pos += curr_y_speed * dt
        
        # ---------------------------------------
        # D. Speichern
        # ---------------------------------------
        history['time'].append(t)
        history['x_pos'].append(curr_x_pos)
        history['y_pos'].append(curr_y_pos)
        # Wir speichern die 'reale' Kraft, die aktuell wirkt (nicht den Sollwert)
        history['x_force'].append(gravity_force_x)
        history['y_force'].append(gravity_force_y)
        history['x_tilt'].append(plate_theta_x)
        history['y_tilt'].append(plate_theta_y)
        
    return history


# ============================================================
# 3. Enhanced Visualization (Wireframe + Shadow + Smart Save)
# ============================================================
def create_combined_animation(history, output_file="simulation.mp4"):
    print("Initializing Animation...")
    
    fig = plt.figure(figsize=(15, 10))
    gs = fig.add_gridspec(2, 2)

    # --- 3D Subplot (Top Left) ---
    ax3d = fig.add_subplot(gs[0, 0], projection='3d')
    ax3d.view_init(elev=25, azim=-55)
    
    # --- 2D Subplots ---
    ax_traj = fig.add_subplot(gs[0, 1])
    ax_traj.set_title("2D Top-Down")
    ax_traj.set_xlim(-0.12, 0.12); ax_traj.set_ylim(-0.12, 0.12); ax_traj.grid(True)
    ax_traj.plot(0, 0, 'rx', markersize=10)
    line_traj, = ax_traj.plot([], [], 'b-', alpha=0.6)
    point_ball_2d, = ax_traj.plot([], [], 'go', markersize=8)

    ax_ts_x = fig.add_subplot(gs[1, 0])
    ax_ts_x.set_title("X-Axis")
    ax_ts_x.set_xlim(0, history['time'][-1]); ax_ts_x.set_ylim(-0.12, 0.12); ax_ts_x.grid(True)
    line_pos_x, = ax_ts_x.plot([], [], 'b-')
    ax_ts_x_f = ax_ts_x.twinx(); ax_ts_x_f.set_ylim(-0.03, 0.03)
    line_force_x, = ax_ts_x_f.plot([], [], 'r--', alpha=0.5)

    ax_ts_y = fig.add_subplot(gs[1, 1])
    ax_ts_y.set_title("Y-Axis")
    ax_ts_y.set_xlim(0, history['time'][-1]); ax_ts_y.set_ylim(-0.12, 0.12); ax_ts_y.grid(True)
    line_pos_y, = ax_ts_y.plot([], [], 'g-')
    ax_ts_y_f = ax_ts_y.twinx(); ax_ts_y_f.set_ylim(-0.03, 0.03)
    line_force_y, = ax_ts_y_f.plot([], [], 'm--', alpha=0.5)

    plt.tight_layout()

    # --- 3D Geometry Setup ---
    L = 0.2
    grid_res = 10
    X_grid = np.linspace(-L/2, L/2, grid_res)
    Y_grid = np.linspace(-L/2, L/2, grid_res)
    X_mesh, Y_mesh = np.meshgrid(X_grid, Y_grid)
    Z_mesh = np.zeros_like(X_mesh)
    
    r_ball = 0.02 

    def update(num):
        t_curr = history['time'][num]
        x_p, y_p = history['x_pos'][num], history['y_pos'][num]
        
        tx = history['x_tilt'][num] 
        ty = -history['y_tilt'][num]
        
        # --- Update 3D ---
        ax3d.clear()
        ax3d.set_title(f"Time: {t_curr:.2f}s | Tx: {np.degrees(tx):.1f}° | Ty: {np.degrees(ty):.1f}°")
        ax3d.set_xlim(-0.12, 0.12); ax3d.set_ylim(-0.12, 0.12); ax3d.set_zlim(-0.1, 0.1)
        ax3d.set_xlabel('X'); ax3d.set_ylabel('Y'); ax3d.set_zlabel('Z')

        Ry = np.array([[np.cos(tx), 0, np.sin(tx)], [0, 1, 0], [-np.sin(tx), 0, np.cos(tx)]])
        Rx = np.array([[1, 0, 0], [0, np.cos(ty), -np.sin(ty)], [0, np.sin(ty), np.cos(ty)]])
        R = Ry @ Rx 

        # Rotate Plate
        flat_coords = np.vstack([X_mesh.ravel(), Y_mesh.ravel(), Z_mesh.ravel()])
        rot_coords = R @ flat_coords
        X_rot = rot_coords[0, :].reshape(grid_res, grid_res)
        Y_rot = rot_coords[1, :].reshape(grid_res, grid_res)
        Z_rot = rot_coords[2, :].reshape(grid_res, grid_res)

        ax3d.plot_wireframe(X_rot, Y_rot, Z_rot, color='gray', alpha=0.5, rstride=1, cstride=1)
        
        # Edges
        corners_0 = np.array([[-L/2, -L/2, 0], [L/2, -L/2, 0], [L/2, L/2, 0], [-L/2, L/2, 0], [-L/2, -L/2, 0]])
        corners_rot = (corners_0 @ R.T)
        ax3d.plot(corners_rot[:,0], corners_rot[:,1], corners_rot[:,2], 'b-', linewidth=2)

        # Ball
        ball_center_0 = np.array([x_p, y_p, r_ball]) 
        ball_rot = ball_center_0 @ R.T
        
        # Shadow
        ax3d.plot([ball_rot[0]], [ball_rot[1]], [-0.1], 'o', color='gray', markersize=8, alpha=0.3)
        ax3d.plot([ball_rot[0], ball_rot[0]], [ball_rot[1], ball_rot[1]], [-0.1, ball_rot[2]], 'k--', linewidth=0.5, alpha=0.3)
        
        # Draw Ball
        ax3d.scatter(ball_rot[0], ball_rot[1], ball_rot[2], color='orange', s=300, edgecolors='k', linewidth=1.5)
        
        # Pivot
        ax3d.scatter(0,0,0, color='k', s=20)

        # Normal Vector
        normal_vec_0 = np.array([0, 0, 0.08])
        normal_vec_rot = normal_vec_0 @ R.T
        ax3d.plot([0, normal_vec_rot[0]], [0, normal_vec_rot[1]], [0, normal_vec_rot[2]], 'r-', linewidth=3, label='Normal Vector')

        # --- Update 2D ---
        line_traj.set_data(history['x_pos'][:num+1], history['y_pos'][:num+1])
        point_ball_2d.set_data([x_p], [y_p])
        
        times = history['time'][:num+1]
        line_pos_x.set_data(times, history['x_pos'][:num+1])
        line_force_x.set_data(times, history['x_force'][:num+1])
        line_pos_y.set_data(times, history['y_pos'][:num+1])
        line_force_y.set_data(times, history['y_force'][:num+1])

    print("Generating frames...")
    ani = animation.FuncAnimation(fig, update, frames=len(history['time']), interval=40, repeat=False)
    
    print(f"Saving video to {output_file}...")
    
    # === AUTOMATISCHE AUSWAHL DES WRITERS ===
    try:
        if output_file.endswith('.mp4'):
            # Hier wird FFmpeg verwendet!
            writer = animation.FFMpegWriter(fps=25)
        else:
            # Fallback für .gif
            writer = animation.PillowWriter(fps=25)
            
        ani.save(output_file, writer=writer)
        print("Success! Video saved.")
    except Exception as e:
        print(f"Error saving video: {e}")
        print("Make sure FFmpeg is installed and added to PATH if you want .mp4.")

    plt.show()



# ============================================================
# EXECUTE
# ============================================================
# Simulation Steps increased since dt=0.01
res = simulate_ball_physics(n_steps=25, dt=0.04, x0=0.08, y0=0.08)

#create_combined_animation(res, output_file="ball_balance.gif")
create_combined_animation(res, output_file="ball_balance_final2.mp4")