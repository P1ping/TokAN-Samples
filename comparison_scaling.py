from scaling_samples_info import samples
from templates import accent_filter_tabs, build_accent_table


systems = [
    ("Source", "source", "{spk}_{sid}.wav"),
    ("Duration x0.5", "tokan_2_x0.5", "{spk}_{sid}.wav"),
    ("Duration x1.0", "tokan_2_x1.0", "{spk}_{sid}.wav"),
    ("Duration x1.5", "tokan_2_x1.5", "{spk}_{sid}.wav"),
]


def get_table(root="./samples", control_width_px=240):
    accent_filter_tabs("table-scaling", samples)
    build_accent_table("table-scaling", systems, samples, root, control_width_px, highlight_prefixes=["Duration"])
