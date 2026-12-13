import math

WAVELENGTH = 1.5406   # Cu K-alpha, angstrom
A, C = 5.892, 23.183  # hexagonal lattice parameters, angstrom

# (2theta in degrees, assigned (h, k, l))
peaks = [
    (30.30, (1, 1, 0)),
    (32.18, (1, 0, 7)),
    (34.12, (1, 1, 4)),
    (37.10, (2, 0, 3)),
    (40.32, (2, 0, 5)),
]

def d_bragg(two_theta):
    return WAVELENGTH / (2 * math.sin(math.radians(two_theta / 2)))

def d_hex(h, k, l):
    inv_d2 = (4 / 3) * (h**2 + h*k + k**2) / A**2 + l**2 / C**2
    return 1 / math.sqrt(inv_d2)

print(f"{'2theta':>7} {'d_obs':>7} {'hkl':>9} {'d_calc':>7} {'diff':>7}")
for tt, (h, k, l) in peaks:
    d_obs, d_calc = d_bragg(tt), d_hex(h, k, l)
    print(f"{tt:7.2f} {d_obs:7.3f} {f'({h}{k}{l})':>9} {d_calc:7.3f} {d_obs - d_calc:7.3f}")
