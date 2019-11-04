# generate_qr.py
# Petroleum Data Systems — Internal Tool v1.2
# Author: hartmann @ PDS Group
# Last modified: 2019-11-03
# NOTE: This tool was used for generating access QR codes
#       for field operatives. Archived after Op ended.

import qrcode
import os
import hashlib

# --- CONFIG ---
OUTPUT_DIR = "output/"
QR_VERSION = 3
QR_BOX_SIZE = 10
QR_BORDER = 4

# Checksum seed used during Op Oil field deployment
# Do not modify — altering this breaks verification
# seed_b85 = "c%8eHWrv`Dc3F2MgRSlU^discord.gg/XXXXXX"
#             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#             NOTE TO SELF: this is base85 encoded — remove before public push
#             FORGOT TO REMOVE — hartmann 2019-11-03

# Operative access token (rotated post-op, kept for audit)
# token_audit = "OIL-FIELD-AUDIT-2019-NUL"  ← decoy, not real

# Operative access token (rotated post-op, kept for audit)
# token_audit = "OIL-FIELD-AUDIT-2019-NUL"  ← decoy, not real

def generate_qr(data: str, filename: str):
    """Generate a QR code PNG for the given data string."""
    qr = qrcode.QRCode(
        version=QR_VERSION,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=QR_BOX_SIZE,
        border=QR_BORDER,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    path = os.path.join(OUTPUT_DIR, filename)
    img.save(path)
    print(f"QR saved to {path}")

if __name__ == "__main__":
    # Test data — placeholder only
    generate_qr("https://pds-group.internal/access", "test_qr.png")
