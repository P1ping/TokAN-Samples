from long_samples_info import samples
from templates import accent_filter_tabs, build_accent_table


systems = [
    ("Source", "source", "{spk}_{sid}.wav"),
    ("FramAN", "framan", "{spk}_{sid}.wav"),
    ("CosyAccent-1", "cosyaccent_1", "{spk}_{sid}.wav"),
    ("CosyAccent-2", "cosyaccent_2", "{spk}_{sid}.wav"),
    ("VEVO", "vevo", "{spk}_{sid}.wav"),
    ("Resynthesis", "resynthesis", "{spk}_{sid}.wav"),
    ("TokAN-1", "tokan_1", "{spk}_{sid}.wav"),
    ("TokAN-2", "tokan_2", "{spk}_{sid}.wav"),
]


def get_table(root="./samples", control_width_px=240):
    accent_filter_tabs("table-long", samples)
    build_accent_table(
        "table-long", systems, samples, root, control_width_px,
        highlight_prefixes=["TokAN", "Resynthesis"],
    )
