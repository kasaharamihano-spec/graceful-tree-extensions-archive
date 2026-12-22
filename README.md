# Graceful Tree Extensions / 优美树的多步扩展与重标号

Research snapshot: 2026-12-20. AI-assisted draft, awaiting independent review. This does not solve the general Graceful Tree Conjecture.

For the specified family of trees of order n ≥ 10, the draft claims a minimum one-time relabeling cost of six vertices for indefinite order-preserving two-edge extensions at a fixed root, when the initial labeling, nonempty history and reset timing are freely chosen.

## Research materials / 研究资料

- [Complete reproducibility archive (255 files)](https://github.com/user-attachments/files/36628576/graceful-tree-extensions-2026-12-20.zip)
- [Chinese threshold manuscript](https://github.com/user-attachments/files/36628581/GTC-threshold-2026-12-20.pdf)
- [English depth manuscript](https://github.com/user-attachments/files/36628582/GTC-depth-EN.pdf)
- [Discussion and review / 讨论与复核](https://github.com/kasaharamihano-spec/graceful-tree-extensions-archive/issues/1)

Extract the archive, enter `graceful-tree-extensions/`, and run `python3 -B check.py` with Python 3.12. Full solver checks require C++17 and Z3; see `threshold/README.md` and `threshold/HANDOFF.md`.

Archive SHA-256: `0914247d44dc03fdc710a03f3cfe27f5b7c9589a59407838e9c05910e5b21f4a`.

Original programs and SMT-LIB inputs are MIT licensed. Manuscripts and media are excluded from that license. Fonts retain their respective SIL OFL licenses.

Suggested citation: kasaharamihano-spec, *Graceful Tree Extensions*, research snapshot, 2026-12-20, GitHub, https://github.com/kasaharamihano-spec/graceful-tree-extensions-archive.
