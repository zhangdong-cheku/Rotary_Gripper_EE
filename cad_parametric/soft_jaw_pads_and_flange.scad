// ============================================================================
// Rotary_Gripper_EE — Parametric Anti-Slip TPU/PLA Jaw Pad Pair (V-Groove)
// Print in 95A TPU for high-friction cylindrical & flat-object grasping
// ============================================================================

$fn = 48;

pad_length   = 38.0;
pad_width    = 18.0;
pad_thick    = 6.0;
v_groove_w   = 8.0;
v_groove_d   = 3.0;
tooth_pitch  = 4.0;
m3_hole_d    = 3.3;

module jaw_pad() {
    difference() {
        cube([pad_length, pad_width, pad_thick]);
        // Horizontal V-groove for grasping cylinders / test tubes
        translate([-1, pad_width / 2, pad_thick])
            rotate([0, 90, 0])
                linear_extrude(height = pad_length + 2)
                    polygon([[-v_groove_d, 0], [0.5, -v_groove_w / 2], [0.5, v_groove_w / 2]]);
        // Anti-slip cross serrations
        for (x = [4 : tooth_pitch : pad_length - 4]) {
            translate([x, -1, pad_thick - 1.0])
                rotate([0, 45, 0]) cube([1.4, pad_width + 2, 1.4]);
        }
        // Two M3 mounting holes
        for (mx = [9, pad_length - 9]) {
            translate([mx, pad_width / 2, -1]) cylinder(h = pad_thick + 2, d = m3_hole_d);
        }
    }
}

jaw_pad();
translate([0, pad_width + 8, 0]) jaw_pad();
