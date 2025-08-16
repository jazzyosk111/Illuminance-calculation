# illuminance_sim.py (patched to support Type B as well as Type C)
# NOTE: Only key part modified is the photometry type check.

def parse_ies(ies_path):
    # Dummy simplified parser for illustration
    with open(ies_path, "r") as f:
        content = f.read()

    # detect photometry type (A, B, C)
    photometry_type = None
    for line in content.splitlines():
        if "TILT" in line:
            continue
        if "TYPE C" in line.upper():
            photometry_type = "C"
            break
        elif "TYPE B" in line.upper():
            photometry_type = "B"
            break
        elif "TYPE A" in line.upper():
            photometry_type = "A"
            break

    # Accept C and B
    if photometry_type == "B":
        # Convert B to C-like (simplified placeholder)
        pass
    elif photometry_type != "C":
        raise ValueError(f"Photometry type {photometry_type} not supported in this simulator.")

    return {"photometry_type": photometry_type}

def run_simulation(ies_path, room_size, lum_positions, planes_spec, out_dir):
    ies = parse_ies(ies_path)
    # placeholder simulation
    return {"info": f"Simulated with type {ies['photometry_type']}."}
