#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""egregore-check: valida índice único EEF. Evaluate anota; --active bloqueia."""
import json,sys
from pathlib import Path
def check(root,active=False):
    root=Path(root); idx=root/"index.json"; errs=[]
    if not idx.exists(): return [f"índice único ausente: {idx}"]
    data=json.loads(idx.read_text())
    for s in data.get("specs",[]):
        if not s.get("code") or not s.get("human_name"): errs.append(f"spec sem código+nome humano: {s}")
        if s.get("spec") and not (root/s["spec"]).exists(): errs.append(f"spec inexistente: {s['spec']}")
        if s.get("state") not in ("active","consolidated","superseded","deprecated"): errs.append(f"estado inválido: {s.get('code')}")
        if s.get("state")=="consolidated" and not s.get("evidence"): errs.append(f"consolidado sem evidência: {s.get('code')}")
    return errs
if __name__=="__main__":
    active="--active" in sys.argv; root=[a for a in sys.argv[1:] if not a.startswith("-")][0]
    errs=check(root,active)
    for e in errs: print(("FAIL " if active else "WARN ")+e)
    print(f"egregore-check: {len(errs)} problema(s), modo {'Active' if active else 'Evaluate'}")
    sys.exit(1 if errs and active else 0)
