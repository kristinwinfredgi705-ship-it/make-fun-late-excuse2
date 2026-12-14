"""A single-sentence late excuse, written for a make.fun bounty.

The image is a modern front-door standoff with a reversal: the
speaker's own smart lock mistakes them for a burglar, locks them
out in their socks, and then texts them a security photo of
themselves pleading with their own door. The owner becomes the
intruder, the door becomes the authority, and every detail — the
socks, the security photo, the pleading — is there to be pictured.
It is one sentence, short enough to say in one breath, and stays
within the kit's 160-character limit for /output/entry.txt.

The program is deterministic and uses no network. It creates
the output directory when necessary, writes the excuse as UTF-8
text, and echoes the same line to standard output.
"""

import os


EXCUSE = (
    "Sorry I'm late — my smart lock mistook me for a burglar, "
    "locked me out in my socks, and texted me a security photo "
    "of me pleading with my own door."
)

OUTPUT_FILE = "/output/entry.txt"


def write_entry():
    """Write EXCUSE to the kit-specified output file."""
    output_directory = os.path.dirname(OUTPUT_FILE)
    os.makedirs(output_directory, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    write_entry()
