# ---------------------------------------------------------------------------
# word_packs/__init__.py — Modular Pack Registry & Auto-Loader for Forguess
#
# Automatically imports each per-pack expansion module in deterministic order
# and merges CLUES, RIDDLES, SYNTHETIC_VOCAB, SYNONYM_GROUPS, and
# PACK_CATEGORIES into word_expansion.py without modifying data/meta.json.
# ---------------------------------------------------------------------------
import importlib

PACK_MODULE_ORDER = (
    "world",
    "history",
    "science",
    "language",
    "nature",
    "craft",
    "pop",
    "sports",
    "cuisine",
    "pinoy",
)


def load_all_packs() -> dict:
    """Import all registered word_packs/*.py modules and aggregate their data."""
    clues = []
    riddles = {}
    synthetic_vocab = {}
    synonym_groups = []
    pack_categories = {}
    loaded_modules = []

    for mod_name in PACK_MODULE_ORDER:
        try:
            mod = importlib.import_module(f"{__name__}.{mod_name}")
        except ModuleNotFoundError:
            continue
        loaded_modules.append(mod_name)

        pack_id = str(getattr(mod, "PACK_ID", mod_name) or mod_name).strip().lower()
        mod_clues = getattr(mod, "CLUES", None) or []
        for blk in mod_clues:
            if not isinstance(blk, dict) or not blk.get("category") or not blk.get("targets"):
                continue
            clues.append(blk)
            pack_categories.setdefault(pack_id, set()).add(blk["category"])

        extra_cats = getattr(mod, "PACK_CATEGORIES", None)
        if isinstance(extra_cats, (set, list, tuple)):
            pack_categories.setdefault(pack_id, set()).update(extra_cats)

        mod_riddles = getattr(mod, "RIDDLES", None) or {}
        if isinstance(mod_riddles, dict):
            riddles.update(mod_riddles)

        mod_synth = getattr(mod, "SYNTHETIC_VOCAB", None) or {}
        if isinstance(mod_synth, dict):
            for k, v in mod_synth.items():
                if k not in synthetic_vocab and v:
                    synthetic_vocab[k] = v

        mod_syns = getattr(mod, "SYNONYM_GROUPS", None) or []
        if isinstance(mod_syns, (list, tuple)):
            for grp in mod_syns:
                if grp:
                    synonym_groups.append(set(grp))

    return {
        "modules": loaded_modules,
        "clues": clues,
        "riddles": riddles,
        "synthetic_vocab": synthetic_vocab,
        "synonym_groups": synonym_groups,
        "pack_categories": pack_categories,
    }
